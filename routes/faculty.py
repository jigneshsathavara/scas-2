from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify, make_response
from datetime import datetime, date
import csv
from io import StringIO
from models.models import db, User, Course, Batch, Subject, StudentProfile, Schedule, Attendance, Mark, TestAssessment
from assessment_data import get_units_for_subject, calculate_normalized_gain, determine_mastery_level
from routes.auth import role_required

faculty_bp = Blueprint('faculty', __name__)

def run_ai_prediction_for_students(students, subject_id):
    predictions = []
    
    for s in students:
        total_att = Attendance.query.filter_by(student_id=s.id, subject_id=subject_id).count()
        present_att = Attendance.query.filter_by(student_id=s.id, subject_id=subject_id, status='Present').count()
        att_rate = (present_att / total_att * 100) if total_att > 0 else 100.0
        
        marks = Mark.query.filter_by(student_id=s.id, subject_id=subject_id).all()
        midterm_marks = [m.marks_obtained / m.max_marks for m in marks if 'Midterm' in m.exam_type]
        midterm_avg = sum(midterm_marks) / len(midterm_marks) if len(midterm_marks) > 0 else 1.0
        
        
        risk_score = 0.0
        risk_score += (1.0 - (att_rate / 100.0)) * 4.5
        risk_score += (1.0 - midterm_avg) * 5.5
        
        if risk_score >= 4.0 or att_rate < 70.0 or midterm_avg < 0.45:
            risk_level = "High Risk"
            risk_color = "danger"
            reason = "Poor midterm score or critically low attendance."
        elif risk_score >= 2.0 or att_rate < 80.0 or midterm_avg < 0.65:
            risk_level = "Medium Risk"
            risk_color = "warning"
            reason = "Borderline attendance/performance metrics."
        else:
            risk_level = "Low Risk"
            risk_color = "success"
            reason = "Satisfactory progress in tests & attendance."
            
        predictions.append({
            'student_id': s.id,
            'name': s.user.name,
            'roll_no': s.roll_no,
            'attendance_rate': round(att_rate, 1),
            'midterm_avg': round(midterm_avg * 100, 1),
            'risk_level': risk_level,
            'risk_color': risk_color,
            'reason': reason
        })
    return predictions

@faculty_bp.route('/dashboard')
@role_required(['faculty'])
def dashboard():
    faculty_id = session.get('user_id')
    subjects = Subject.query.filter_by(faculty_id=faculty_id).all()
    
    schedules = Schedule.query.filter(Schedule.subject_id.in_([s.id for s in subjects])).all() if subjects else []
    
    at_risk_students = []
    for sub in subjects:
        batches = Batch.query.filter_by(course_id=sub.course_id).all()
        for b in batches:
            students = StudentProfile.query.filter_by(batch_id=b.id).all()
            preds = run_ai_prediction_for_students(students, sub.id)
            for p in preds:
                if p['risk_level'] != 'Low Risk':
                    p['subject'] = sub.name
                    p['batch'] = b.name
                    at_risk_students.append(p)
                    
    return render_template(
        'faculty/dashboard.html',
        subjects=subjects,
        schedules=schedules,
        at_risk_students=at_risk_students[:10]
    )

@faculty_bp.route('/attendance', methods=['GET', 'POST'])
@role_required(['faculty'])
def attendance():
    faculty_id = session.get('user_id')
    subjects = Subject.query.filter_by(faculty_id=faculty_id).all()
    
    selected_subject_id = request.args.get('subject_id', type=int)
    selected_batch_id = request.args.get('batch_id', type=int)
    selected_date_str = request.args.get('date', default=date.today().isoformat())
    selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date()
    
    batches = []
    students = []
    attendance_records = {}
    
    if selected_subject_id:
        sub = Subject.query.get(selected_subject_id)
        if sub:
            batches = Batch.query.filter_by(course_id=sub.course_id).all()
            
    if selected_subject_id and selected_batch_id:
        students = StudentProfile.query.filter_by(batch_id=selected_batch_id).all()
        logs = Attendance.query.filter_by(
            subject_id=selected_subject_id, 
            date=selected_date
        ).all()
        attendance_records = {log.student_id: log.status for log in logs}
        
    if request.method == 'POST':
        sub_id = request.form.get('subject_id', type=int)
        bat_id = request.form.get('batch_id', type=int)
        att_date_str = request.form.get('date')
        att_date = datetime.strptime(att_date_str, '%Y-%m-%d').date()
        
        students_to_mark = StudentProfile.query.filter_by(batch_id=bat_id).all()
        
        for s in students_to_mark:
            status = 'Present' if request.form.get(f'status_{s.id}') == 'on' else 'Absent'
            
            log = Attendance.query.filter_by(
                student_id=s.id, 
                subject_id=sub_id, 
                date=att_date
            ).first()
            
            if log:
                log.status = status
            else:
                new_log = Attendance(
                    student_id=s.id, 
                    subject_id=sub_id, 
                    date=att_date, 
                    status=status
                )
                db.session.add(new_log)
                
        db.session.commit()
        flash(f'Attendance recorded for date: {att_date_str}', 'success')
        return redirect(url_for('faculty.attendance', subject_id=sub_id, batch_id=bat_id, date=att_date_str))
        
    return render_template(
        'faculty/attendance.html',
        subjects=subjects,
        batches=batches,
        students=students,
        attendance_records=attendance_records,
        selected_subject_id=selected_subject_id,
        selected_batch_id=selected_batch_id,
        selected_date=selected_date_str
    )

@faculty_bp.route('/attendance/upload_csv', methods=['POST'])
@role_required(['faculty'])
def upload_attendance_csv():
    if 'file' not in request.files:
        flash('No file uploaded.', 'danger')
        return redirect(url_for('faculty.attendance'))
        
    file = request.files['file']
    if file.filename == '' or not file.filename.endswith('.csv'):
        flash('Invalid file. Only CSV uploads are supported.', 'danger')
        return redirect(url_for('faculty.attendance'))
        
    subject_id = request.form.get('subject_id', type=int)
    att_date_str = request.form.get('date', default=date.today().isoformat())
    att_date = datetime.strptime(att_date_str, '%Y-%m-%d').date()
    
    try:
        from io import TextIOWrapper
        csv_file = TextIOWrapper(file.stream, encoding='utf-8')
        reader = csv.DictReader(csv_file)
        
        success_count = 0
        skipped_count = 0
        
        for row in reader:
            roll_no = row.get('roll_no', '').strip()
            status = row.get('status', 'Present').strip().capitalize()
            if status not in ['Present', 'Absent', 'Late', 'Excused']:
                status = 'Present'
                
            student = StudentProfile.query.filter_by(roll_no=roll_no).first()
            if not student:
                skipped_count += 1
                continue
                
            log = Attendance.query.filter_by(
                student_id=student.id,
                subject_id=subject_id,
                date=att_date
            ).first()
            
            if log:
                log.status = status
            else:
                new_log = Attendance(
                    student_id=student.id,
                    subject_id=subject_id,
                    date=att_date,
                    status=status
                )
                db.session.add(new_log)
            success_count += 1
            
        db.session.commit()
        flash(f'Attendance CSV Upload complete! Imported: {success_count}, Skipped: {skipped_count}.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Failed to parse Attendance CSV: {str(e)}', 'danger')
        
    return redirect(url_for('faculty.attendance', subject_id=subject_id, date=att_date_str))

@faculty_bp.route('/marks', methods=['GET', 'POST'])
@role_required(['faculty'])
def marks():
    faculty_id = session.get('user_id')
    subjects = Subject.query.filter_by(faculty_id=faculty_id).all()
    
    selected_subject_id = request.args.get('subject_id', type=int)
    selected_batch_id = request.args.get('batch_id', type=int)
    selected_exam = request.args.get('exam_type', default='Midterm 1')
    
    batches = []
    students = []
    marks_records = {}
    
    if selected_subject_id:
        sub = Subject.query.get(selected_subject_id)
        if sub:
            batches = Batch.query.filter_by(course_id=sub.course_id).all()
            
    if selected_subject_id and selected_batch_id:
        students = StudentProfile.query.filter_by(batch_id=selected_batch_id).all()
        logs = Mark.query.filter_by(
            subject_id=selected_subject_id,
            exam_type=selected_exam
        ).all()
        marks_records = {log.student_id: log.marks_obtained for log in logs}
        
    if request.method == 'POST':
        sub_id = request.form.get('subject_id', type=int)
        bat_id = request.form.get('batch_id', type=int)
        exam_type = request.form.get('exam_type')
        max_marks = float(request.form.get('max_marks', 100))
        
        students_to_mark = StudentProfile.query.filter_by(batch_id=bat_id).all()
        
        for s in students_to_mark:
            val = request.form.get(f'marks_{s.id}')
            if val is not None and val.strip() != '':
                obtained = float(val)
                
                record = Mark.query.filter_by(
                    student_id=s.id,
                    subject_id=sub_id,
                    exam_type=exam_type
                ).first()
                
                if record:
                    record.marks_obtained = obtained
                    record.max_marks = max_marks
                else:
                    new_record = Mark(
                        student_id=s.id,
                        subject_id=sub_id,
                        exam_type=exam_type,
                        marks_obtained=obtained,
                        max_marks=max_marks
                    )
                    db.session.add(new_record)
                    
        db.session.commit()
        flash(f'Exam results updated for {exam_type}', 'success')
        return redirect(url_for('faculty.marks', subject_id=sub_id, batch_id=bat_id, exam_type=exam_type))
        
    return render_template(
        'faculty/marks.html',
        subjects=subjects,
        batches=batches,
        students=students,
        marks_records=marks_records,
        selected_subject_id=selected_subject_id,
        selected_batch_id=selected_batch_id,
        selected_exam=selected_exam
    )

@faculty_bp.route('/marks/upload_csv', methods=['POST'])
@role_required(['faculty'])
def upload_marks_csv():
    if 'file' not in request.files:
        flash('No file uploaded.', 'danger')
        return redirect(url_for('faculty.marks'))
        
    file = request.files['file']
    if file.filename == '' or not file.filename.endswith('.csv'):
        flash('Invalid file. Only CSV uploads are supported.', 'danger')
        return redirect(url_for('faculty.marks'))
        
    subject_id = request.form.get('subject_id', type=int)
    exam_type = request.form.get('exam_type', default='Midterm 1')
    max_marks = float(request.form.get('max_marks', 100))
    
    try:
        from io import TextIOWrapper
        csv_file = TextIOWrapper(file.stream, encoding='utf-8')
        reader = csv.DictReader(csv_file)
        
        success_count = 0
        skipped_count = 0
        
        for row in reader:
            roll_no = row.get('roll_no', '').strip()
            marks_str = row.get('marks_obtained', row.get('marks', row.get('sub1_marks', ''))).strip()
            
            if not roll_no or not marks_str:
                skipped_count += 1
                continue
                
            try:
                obtained = float(marks_str)
            except ValueError:
                skipped_count += 1
                continue
                
            student = StudentProfile.query.filter_by(roll_no=roll_no).first()
            if not student:
                skipped_count += 1
                continue
                
            record = Mark.query.filter_by(
                student_id=student.id,
                subject_id=subject_id,
                exam_type=exam_type
            ).first()
            
            if record:
                record.marks_obtained = obtained
                record.max_marks = max_marks
            else:
                new_record = Mark(
                    student_id=student.id,
                    subject_id=subject_id,
                    exam_type=exam_type,
                    marks_obtained=obtained,
                    max_marks=max_marks
                )
                db.session.add(new_record)
            success_count += 1
            
        db.session.commit()
        flash(f'Marks CSV Upload complete! Imported/Updated: {success_count}, Skipped: {skipped_count}.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Failed to parse Marks CSV: {str(e)}', 'danger')
        
    return redirect(url_for('faculty.marks', subject_id=subject_id, exam_type=exam_type))

@faculty_bp.route('/schedule', methods=['GET', 'POST'])
@role_required(['faculty'])
def schedule():
    faculty_id = session.get('user_id')
    subjects = Subject.query.filter_by(faculty_id=faculty_id).all()
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'add':
            subject_id = request.form.get('subject_id')
            batch_id = request.form.get('batch_id')
            day_of_week = request.form.get('day_of_week')
            start_time = request.form.get('start_time')
            end_time = request.form.get('end_time')
            room = request.form.get('room').strip()
            
            new_schedule = Schedule(
                subject_id=subject_id, batch_id=batch_id, 
                day_of_week=day_of_week, start_time=start_time, 
                end_time=end_time, room=room
            )
            db.session.add(new_schedule)
            db.session.commit()
            flash('Lecture scheduled successfully.', 'success')
            
        elif action == 'delete':
            schedule_id = request.form.get('schedule_id')
            sched = Schedule.query.get(schedule_id)
            if sched:
                db.session.delete(sched)
                db.session.commit()
                flash('Lecture removed from schedule.', 'success')
                
        return redirect(url_for('faculty.schedule'))
        
    schedules = Schedule.query.filter(Schedule.subject_id.in_([s.id for s in subjects])).all() if subjects else []
    course_ids = list(set([s.course_id for s in subjects]))
    batches = Batch.query.filter(Batch.course_id.in_(course_ids)).all() if course_ids else []
    
    return render_template(
        'faculty/schedule.html',
        subjects=subjects,
        batches=batches,
        schedules=schedules
    )

@faculty_bp.route('/reports/attendance/<int:subject_id>/<int:batch_id>')
@role_required(['faculty'])
def download_attendance_report(subject_id, batch_id):
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Roll No', 'Student Name', 'Present Classes', 'Total Classes', 'Attendance %'])
    
    students = StudentProfile.query.filter_by(batch_id=batch_id).all()
    for s in students:
        total_att = Attendance.query.filter_by(student_id=s.id, subject_id=subject_id).count()
        present_att = Attendance.query.filter_by(student_id=s.id, subject_id=subject_id, status='Present').count()
        rate = (present_att / total_att * 100) if total_att > 0 else 100.0
        cw.writerow([s.roll_no, s.user.name, present_att, total_att, round(rate, 2)])
        
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = f"attachment; filename=attendance_report_subject_{subject_id}.csv"
    output.headers["Content-type"] = "text/csv"
    return output

@faculty_bp.route('/reports/marks/<int:subject_id>/<int:batch_id>/<exam_type>')
@role_required(['faculty'])
def download_marks_report(subject_id, batch_id, exam_type):
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Roll No', 'Student Name', 'Exam Type', 'Marks Obtained', 'Max Marks', 'Percentage %'])
    
    students = StudentProfile.query.filter_by(batch_id=batch_id).all()
    for s in students:
        record = Mark.query.filter_by(student_id=s.id, subject_id=subject_id, exam_type=exam_type).first()
        if record:
            perc = (record.marks_obtained / record.max_marks * 100)
            cw.writerow([s.roll_no, s.user.name, exam_type, record.marks_obtained, record.max_marks, round(perc, 2)])
        else:
            cw.writerow([s.roll_no, s.user.name, exam_type, 'N/A', 'N/A', 'N/A'])
            
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = f"attachment; filename=marks_report_{exam_type.replace(' ', '_')}.csv"
    output.headers["Content-type"] = "text/csv"
    return output

@faculty_bp.route('/reports/attendance/<int:subject_id>/<int:batch_id>/print')
@role_required(['faculty'])
def print_attendance_report(subject_id, batch_id):
    subject = Subject.query.get_or_404(subject_id)
    batch = Batch.query.get_or_404(batch_id)
    students = StudentProfile.query.filter_by(batch_id=batch_id).all()
    
    attendance_summary = []
    for s in students:
        total_att = Attendance.query.filter_by(student_id=s.id, subject_id=subject_id).count()
        present_att = Attendance.query.filter_by(student_id=s.id, subject_id=subject_id, status='Present').count()
        rate = (present_att / total_att * 100) if total_att > 0 else 100.0
        attendance_summary.append({
            'student': s,
            'present': present_att,
            'total': total_att,
            'rate': round(rate, 1)
        })
        
    return render_template(
        'faculty/print_attendance.html',
        subject=subject,
        batch=batch,
        attendance_summary=attendance_summary
    )

@faculty_bp.route('/reports/marks/<int:subject_id>/<int:batch_id>/<exam_type>/print')
@role_required(['faculty'])
def print_marks_report(subject_id, batch_id, exam_type):
    subject = Subject.query.get_or_404(subject_id)
    batch = Batch.query.get_or_404(batch_id)
    students = StudentProfile.query.filter_by(batch_id=batch_id).all()
    
    marks_summary = []
    for s in students:
        record = Mark.query.filter_by(student_id=s.id, subject_id=subject_id, exam_type=exam_type).first()
        marks_summary.append({
            'student': s,
            'record': record
        })
        
    return render_template(
        'faculty/print_marks.html',
        subject=subject,
        batch=batch,
        exam_type=exam_type,
        marks_summary=marks_summary
    )

@faculty_bp.route('/assessment-analytics')
@role_required(['faculty'])
def assessment_analytics():
    faculty_id = session.get('user_id')
    subjects = Subject.query.filter_by(faculty_id=faculty_id).all()
    if not subjects:
        flash('No subjects currently assigned to your faculty profile.', 'info')
        return render_template('faculty/assessment_analytics.html', subjects=[], selected_subject=None)
        
    subject_id = request.args.get('subject_id', type=int)
    unit_number = request.args.get('unit_number', type=int, default=1)
    
    selected_subject = None
    if subject_id:
        selected_subject = Subject.query.filter_by(id=subject_id, faculty_id=faculty_id).first()
        
    if not selected_subject:
        selected_subject = subjects[0]
        
    units = get_units_for_subject(selected_subject.code)
    current_unit = next((u for u in units if u['unit_number'] == unit_number), units[0])
    unit_number = current_unit['unit_number']
    unit_title = current_unit['title']
    
    batches = Batch.query.filter_by(course_id=selected_subject.course_id).all()
    batch_ids = [b.id for b in batches]
    students = StudentProfile.query.filter(StudentProfile.batch_id.in_(batch_ids)).all() if batch_ids else []
    
    student_evaluations = []
    total_pre = 0.0
    pre_count = 0
    total_post = 0.0
    post_count = 0
    total_gain = 0.0
    gain_count = 0
    
    high_gain_count = 0
    medium_gain_count = 0
    low_gain_count = 0
    remedial_count = 0
    
    for s in students:
        pre = TestAssessment.query.filter_by(
            student_id=s.id,
            subject_id=selected_subject.id,
            unit_number=unit_number,
            test_type='pre-test'
        ).order_by(TestAssessment.submitted_at.desc()).first()
        
        post = TestAssessment.query.filter_by(
            student_id=s.id,
            subject_id=selected_subject.id,
            unit_number=unit_number,
            test_type='post-test'
        ).order_by(TestAssessment.submitted_at.desc()).first()
        
        pre_pct = pre.percentage if pre else None
        post_pct = post.percentage if post else None
        
        if pre_pct is not None:
            total_pre += pre_pct
            pre_count += 1
            
        if post_pct is not None:
            total_post += post_pct
            post_count += 1
            
        norm_gain = None
        gain_label = "Pending Post-Test" if pre_pct is not None else "Not Attempted"
        badge_class = "secondary"
        abs_gain = None
        remedial_flag = False
        
        if pre_pct is not None and post_pct is not None:
            norm_gain, gain_label, badge_class, abs_gain = calculate_normalized_gain(pre_pct, post_pct)
            total_gain += norm_gain
            gain_count += 1
            
            if norm_gain >= 0.70:
                high_gain_count += 1
            elif norm_gain >= 0.30:
                medium_gain_count += 1
            else:
                low_gain_count += 1
                
            if post_pct < 50.0 or norm_gain < 0.30:
                remedial_flag = True
                remedial_count += 1
        elif post_pct is not None and post_pct < 50.0:
            remedial_flag = True
            remedial_count += 1
            
        mastery = post.mastery_level if post else (pre.mastery_level if pre else "Unassessed")
        
        student_evaluations.append({
            'student': s,
            'pre_score': pre.score if pre else None,
            'pre_pct': pre_pct,
            'post_score': post.score if post else None,
            'post_pct': post_pct,
            'abs_gain': abs_gain,
            'norm_gain': norm_gain,
            'gain_label': gain_label,
            'badge_class': badge_class,
            'mastery': mastery,
            'remedial_flag': remedial_flag
        })
        
    avg_pre_pct = round(total_pre / pre_count, 1) if pre_count > 0 else 0.0
    avg_post_pct = round(total_post / post_count, 1) if post_count > 0 else 0.0
    avg_gain = round(total_gain / gain_count, 3) if gain_count > 0 else 0.0
    
    if avg_gain >= 0.70:
        pedagogical_impact = "Highly Effective Pedagogy (Exemplary Gain)"
        impact_badge_class = "success"
    elif avg_gain >= 0.30:
        pedagogical_impact = "Satisfactory Progress (Standard Gain)"
        impact_badge_class = "indigo"
    elif gain_count > 0:
        pedagogical_impact = "Needs Reinforcement (Low Gain Cohort)"
        impact_badge_class = "warning"
    else:
        pedagogical_impact = "Evaluation Underway"
        impact_badge_class = "secondary"
        
    return render_template(
        'faculty/assessment_analytics.html',
        subjects=subjects,
        selected_subject=selected_subject,
        units=units,
        unit_number=unit_number,
        unit_title=unit_title,
        students=students,
        student_evaluations=student_evaluations,
        avg_pre_pct=avg_pre_pct,
        avg_post_pct=avg_post_pct,
        avg_gain=avg_gain,
        pedagogical_impact=pedagogical_impact,
        impact_badge_class=impact_badge_class,
        pre_count=pre_count,
        post_count=post_count,
        gain_count=gain_count,
        high_gain_count=high_gain_count,
        medium_gain_count=medium_gain_count,
        low_gain_count=low_gain_count,
        remedial_count=remedial_count
    )

@faculty_bp.route('/assessment-analytics/record', methods=['GET', 'POST'])
@role_required(['faculty'])
def record_assessment():
    faculty_id = session.get('user_id')
    subjects = Subject.query.filter_by(faculty_id=faculty_id).all()
    if not subjects:
        flash('No subjects assigned.', 'danger')
        return redirect(url_for('faculty.dashboard'))
        
    if request.method == 'POST':
        subject_id = request.form.get('subject_id', type=int)
        unit_number = request.form.get('unit_number', type=int)
        test_type = request.form.get('test_type')
        
        subject = Subject.query.filter_by(id=subject_id, faculty_id=faculty_id).first()
        if not subject or test_type not in ['pre-test', 'post-test']:
            flash('Invalid subject or assessment type.', 'danger')
            return redirect(url_for('faculty.record_assessment'))
            
        units = get_units_for_subject(subject.code)
        current_unit = next((u for u in units if u['unit_number'] == unit_number), units[0])
        unit_title = current_unit['title']
        
        batches = Batch.query.filter_by(course_id=subject.course_id).all()
        batch_ids = [b.id for b in batches]
        students = StudentProfile.query.filter(StudentProfile.batch_id.in_(batch_ids)).all() if batch_ids else []
        
        recorded_count = 0
        for s in students:
            score_str = request.form.get(f"score_{s.id}", "").strip()
            if score_str != "":
                try:
                    score_val = float(score_str)
                    if 0.0 <= score_val <= 25.0:
                        percentage = round((score_val / 25.0) * 100.0, 1)
                        mastery, _ = determine_mastery_level(percentage)
                        
                        existing = TestAssessment.query.filter_by(
                            student_id=s.id,
                            subject_id=subject.id,
                            unit_number=unit_number,
                            test_type=test_type
                        ).first()
                        
                        if existing:
                            existing.score = score_val
                            existing.percentage = percentage
                            existing.mastery_level = mastery
                            existing.submitted_at = datetime.utcnow()
                        else:
                            new_rec = TestAssessment(
                                student_id=s.id,
                                subject_id=subject.id,
                                unit_number=unit_number,
                                unit_title=unit_title,
                                test_type=test_type,
                                score=score_val,
                                total_questions=25,
                                percentage=percentage,
                                mastery_level=mastery,
                                submitted_at=datetime.utcnow()
                            )
                            db.session.add(new_rec)
                        recorded_count += 1
                except ValueError:
                    continue
                    
        db.session.commit()
        flash(f"Successfully recorded {recorded_count} {test_type} scores for {subject.code} Unit {unit_number}.", 'success')
        return redirect(url_for('faculty.assessment_analytics', subject_id=subject.id, unit_number=unit_number))
        
    subject_id = request.args.get('subject_id', type=int)
    unit_number = request.args.get('unit_number', type=int, default=1)
    test_type = request.args.get('test_type', default='pre-test')
    
    selected_subject = None
    if subject_id:
        selected_subject = Subject.query.filter_by(id=subject_id, faculty_id=faculty_id).first()
    if not selected_subject:
        selected_subject = subjects[0]
        
    units = get_units_for_subject(selected_subject.code)
    current_unit = next((u for u in units if u['unit_number'] == unit_number), units[0])
    
    batches = Batch.query.filter_by(course_id=selected_subject.course_id).all()
    batch_ids = [b.id for b in batches]
    students = StudentProfile.query.filter(StudentProfile.batch_id.in_(batch_ids)).all() if batch_ids else []
    
    for s in students:
        rec = TestAssessment.query.filter_by(
            student_id=s.id,
            subject_id=selected_subject.id,
            unit_number=unit_number,
            test_type=test_type
        ).first()
        s.current_assessment_score = rec.score if rec else ""
        
    return render_template(
        'faculty/record_assessment.html',
        subjects=subjects,
        selected_subject=selected_subject,
        units=units,
        unit_number=unit_number,
        test_type=test_type,
        students=students
    )

@faculty_bp.route('/assessment-analytics/download')
@role_required(['faculty'])
def download_class_assessment():
    faculty_id = session.get('user_id')
    subject_id = request.args.get('subject_id', type=int)
    unit_number = request.args.get('unit_number', type=int, default=1)
    
    subject = Subject.query.filter_by(id=subject_id, faculty_id=faculty_id).first()
    if not subject:
        flash('Subject not found or unauthorized.', 'danger')
        return redirect(url_for('faculty.dashboard'))
        
    units = get_units_for_subject(subject.code)
    current_unit = next((u for u in units if u['unit_number'] == unit_number), units[0])
    
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow([
        'Student USN / Roll No', 'Student Name', 'Subject Code', 'Subject Name',
        'Unit Number', 'Unit Title', 'Pre-Test Score (/25)', 'Pre-Test %',
        'Post-Test Score (/25)', 'Post-Test %', 'Absolute Gain (Δ%)',
        "Hake's Normalized Gain (g)", 'Pedagogical Evaluation', 'Mastery Band', 'Remedial Required'
    ])
    
    batches = Batch.query.filter_by(course_id=subject.course_id).all()
    batch_ids = [b.id for b in batches]
    students = StudentProfile.query.filter(StudentProfile.batch_id.in_(batch_ids)).all() if batch_ids else []
    
    for s in students:
        pre = TestAssessment.query.filter_by(
            student_id=s.id, subject_id=subject.id, unit_number=unit_number, test_type='pre-test'
        ).first()
        post = TestAssessment.query.filter_by(
            student_id=s.id, subject_id=subject.id, unit_number=unit_number, test_type='post-test'
        ).first()
        
        pre_sc = pre.score if pre else 'N/A'
        pre_pct = pre.percentage if pre else 'N/A'
        post_sc = post.score if post else 'N/A'
        post_pct = post.percentage if post else 'N/A'
        
        abs_g = 'N/A'
        norm_g = 'N/A'
        interp = 'Not Evaluated'
        mastery = 'N/A'
        remedial = 'No'
        
        if pre and post:
            g, interp, _, abs_diff = calculate_normalized_gain(pre.percentage, post.percentage)
            abs_g = f"{abs_diff}%"
            norm_g = g
            mastery = post.mastery_level
            if post.percentage < 50.0 or g < 0.30:
                remedial = 'YES (Remedial Alert)'
        elif post:
            mastery = post.mastery_level
            if post.percentage < 50.0:
                remedial = 'YES (Low Post-Test)'
        elif pre:
            mastery = pre.mastery_level
            
        cw.writerow([
            s.roll_no, s.user.name, subject.code, subject.name,
            unit_number, current_unit['title'], pre_sc, pre_pct,
            post_sc, post_pct, abs_g, norm_g, interp, mastery, remedial
        ])
        
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = f"attachment; filename=class_assessment_{subject.code}_Unit{unit_number}.csv"
    output.headers["Content-type"] = "text/csv"
    return output

