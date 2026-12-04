from flask import Blueprint, render_template, request, redirect, url_for, flash, session, make_response
import csv
import random
import string
from datetime import datetime
from io import StringIO
from models.models import db, User, Course, Batch, Subject, StudentProfile, Schedule, Attendance, Mark, FeePayment, Result, LeaveApplication, TestAssessment
from assessment_data import get_units_for_subject, get_questions_for_test, calculate_normalized_gain, determine_mastery_level
from routes.auth import role_required

student_bp = Blueprint('student', __name__)

@student_bp.route('/dashboard')
@role_required(['student'])
def dashboard():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    subjects = Subject.query.filter_by(course_id=student.course_id).all()
    
    subject_attendance = []
    total_present = 0
    total_sessions = 0
    
    for sub in subjects:
        pres = Attendance.query.filter_by(student_id=student.id, subject_id=sub.id, status='Present').count()
        tot = Attendance.query.filter_by(student_id=student.id, subject_id=sub.id).count()
        rate = (pres / tot * 100) if tot > 0 else 100.0
        
        subject_attendance.append({
            'subject_name': sub.name,
            'subject_code': sub.code,
            'present': pres,
            'total': tot,
            'rate': round(rate, 1)
        })
        total_present += pres
        total_sessions += tot
        
    overall_attendance = (total_present / total_sessions * 100) if total_sessions > 0 else 100.0
    
    marks = Mark.query.filter_by(student_id=student.id).all()
    gpa_base = 0.0
    if marks:
        percentage_avg = sum((m.marks_obtained / m.max_marks * 100) for m in marks) / len(marks)
        gpa_base = (percentage_avg / 10.0)
    else:
        gpa_base = 0.0
        
    today_name = datetime.now().strftime('%A')
    schedules = Schedule.query.filter_by(batch_id=student.batch_id, day_of_week=today_name).all()
    
    pending_bill = FeePayment.query.filter_by(student_id=student.id, status='Pending').first()
    
    return render_template(
        'student/dashboard.html',
        student=student,
        subject_attendance=subject_attendance,
        overall_attendance=round(overall_attendance, 1),
        gpa=round(gpa_base, 2),
        today_schedules=schedules,
        pending_bill=pending_bill
    )

@student_bp.route('/academic')
@role_required(['student'])
def academic():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    subjects = Subject.query.filter_by(course_id=student.course_id).all()
    
    academic_summary = []
    for sub in subjects:
        pres = Attendance.query.filter_by(student_id=student.id, subject_id=sub.id, status='Present').count()
        tot = Attendance.query.filter_by(student_id=student.id, subject_id=sub.id).count()
        att_rate = (pres / tot * 100) if tot > 0 else 100.0
        
        marks_list = Mark.query.filter_by(student_id=student.id, subject_id=sub.id).all()
        
        academic_summary.append({
            'subject': sub,
            'present': pres,
            'total': tot,
            'attendance_rate': round(att_rate, 1),
            'marks': marks_list
        })
        
    return render_template(
        'student/academic.html',
        student=student,
        academic_summary=academic_summary
    )

@student_bp.route('/payment', methods=['GET', 'POST'])
@role_required(['student'])
def payment():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    if request.method == 'POST':
        payment_id = request.form.get('payment_id', type=int)
        card_no = request.form.get('card_number')
        
        bill = FeePayment.query.filter_by(id=payment_id, student_id=student.id).first()
        if bill and bill.status == 'Pending':
            bill.status = 'Paid'
            bill.payment_date = datetime.now()
            
            txn_hash = ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
            bill.transaction_id = f"TXN-{txn_hash}"
            bill.receipt_no = f"REC-{student.roll_no}-{random.randint(1000, 9999)}"
            
            db.session.commit()
            flash('Mock Tuition Fee paid successfully! Receipt generated.', 'success')
            return redirect(url_for('student.receipt', payment_id=bill.id))
            
    bills = FeePayment.query.filter_by(student_id=student.id).order_by(FeePayment.status.desc(), FeePayment.payment_date.desc()).all()
    return render_template('student/payment.html', student=student, bills=bills)

@student_bp.route('/receipt/<int:payment_id>')
@role_required(['student'])
def receipt(payment_id):
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    payment = FeePayment.query.filter_by(id=payment_id, student_id=student.id, status='Paid').first()
    if not payment:
        flash('Receipt not found or payment is incomplete.', 'danger')
        return redirect(url_for('student.payment'))
        
    return render_template('student/receipt.html', student=student, payment=payment)

@student_bp.route('/reports/academic')
@role_required(['student'])
def download_student_report():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Subject Code', 'Subject Name', 'Exam Type', 'Marks Obtained', 'Max Marks', 'Percentage %'])
    
    marks = Mark.query.filter_by(student_id=student.id).join(Subject).all()
    for m in marks:
        perc = (m.marks_obtained / m.max_marks * 100)
        cw.writerow([m.subject.code, m.subject.name, m.exam_type, m.marks_obtained, m.max_marks, round(perc, 2)])
        
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = f"attachment; filename=academic_report_{student.roll_no}.csv"
    output.headers["Content-type"] = "text/csv"
    return output

@student_bp.route('/reports/academic/print')
@role_required(['student'])
def print_student_report():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    subjects = Subject.query.filter_by(course_id=student.course_id).all()
    
    academic_summary = []
    for sub in subjects:
        pres = Attendance.query.filter_by(student_id=student.id, subject_id=sub.id, status='Present').count()
        tot = Attendance.query.filter_by(student_id=student.id, subject_id=sub.id).count()
        att_rate = (pres / tot * 100) if tot > 0 else 100.0
        
        marks_list = Mark.query.filter_by(student_id=student.id, subject_id=sub.id).all()
        
        academic_summary.append({
            'subject': sub,
            'present': pres,
            'total': tot,
            'attendance_rate': round(att_rate, 1),
            'marks': marks_list
        })
        
    return render_template(
        'student/print_academic.html',
        student=student,
        academic_summary=academic_summary
    )

@student_bp.route('/results')
@role_required(['student'])
def results():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    student_results = Result.query.filter_by(student_id=student.id).all()
    
    semesters_data = {}
    for r in student_results:
        percentage = (r.marks_obtained / r.max_marks * 100) if r.max_marks > 0 else 0
        if percentage >= 90:
            gp = 10
            grade = 'O'
        elif percentage >= 80:
            gp = 9
            grade = 'A+'
        elif percentage >= 70:
            gp = 8
            grade = 'A'
        elif percentage >= 60:
            gp = 7
            grade = 'B+'
        elif percentage >= 50:
            gp = 6
            grade = 'B'
        elif percentage >= 40:
            gp = 5
            grade = 'C'
        else:
            gp = 0
            grade = 'F'
            
        sem = r.semester
        if sem not in semesters_data:
            semesters_data[sem] = {
                'results': [],
                'total_credits': 0,
                'weighted_points': 0
            }
            
        semesters_data[sem]['results'].append({
            'subject_code': r.subject.code,
            'subject_name': r.subject.name,
            'marks_obtained': r.marks_obtained,
            'max_marks': r.max_marks,
            'percentage': round(percentage, 2),
            'credits': r.credits,
            'grade': grade,
            'grade_point': gp
        })
        semesters_data[sem]['total_credits'] += r.credits
        semesters_data[sem]['weighted_points'] += gp * r.credits
        
    total_gpa_credits = 0
    total_gpa_weighted_points = 0
    for sem, data in semesters_data.items():
        sgpa = (data['weighted_points'] / data['total_credits']) if data['total_credits'] > 0 else 0.0
        data['sgpa'] = round(sgpa, 2)
        total_gpa_credits += data['total_credits']
        total_gpa_weighted_points += data['weighted_points']
        
    cgpa = (total_gpa_weighted_points / total_gpa_credits) if total_gpa_credits > 0 else 0.0
    cgpa = round(cgpa, 2)
    
    sorted_semesters = sorted(semesters_data.keys())
    
    return render_template(
        'student/results.html',
        student=student,
        semesters_data=semesters_data,
        sorted_semesters=sorted_semesters,
        cgpa=cgpa
    )

@student_bp.route('/results/download')
@role_required(['student'])
def download_results():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Semester', 'Subject Code', 'Subject Name', 'Marks Obtained', 'Max Marks', 'Credits', 'Grade'])
    
    student_results = Result.query.filter_by(student_id=student.id).all()
    for r in student_results:
        percentage = (r.marks_obtained / r.max_marks * 100) if r.max_marks > 0 else 0
        if percentage >= 90:
            grade = 'O'
        elif percentage >= 80:
            grade = 'A+'
        elif percentage >= 70:
            grade = 'A'
        elif percentage >= 60:
            grade = 'B+'
        elif percentage >= 50:
            grade = 'B'
        elif percentage >= 40:
            grade = 'C'
        else:
            grade = 'F'
        cw.writerow([r.semester, r.subject.code, r.subject.name, r.marks_obtained, r.max_marks, r.credits, grade])
        
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = f"attachment; filename=results_report_{student.roll_no}.csv"
    output.headers["Content-type"] = "text/csv"
    return output

@student_bp.route('/results/print')
@role_required(['student'])
def print_results():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    student_results = Result.query.filter_by(student_id=student.id).all()
    
    semesters_data = {}
    for r in student_results:
        percentage = (r.marks_obtained / r.max_marks * 100) if r.max_marks > 0 else 0
        if percentage >= 90:
            gp = 10
            grade = 'O'
        elif percentage >= 80:
            gp = 9
            grade = 'A+'
        elif percentage >= 70:
            gp = 8
            grade = 'A'
        elif percentage >= 60:
            gp = 7
            grade = 'B+'
        elif percentage >= 50:
            gp = 6
            grade = 'B'
        elif percentage >= 40:
            gp = 5
            grade = 'C'
        else:
            gp = 0
            grade = 'F'
            
        sem = r.semester
        if sem not in semesters_data:
            semesters_data[sem] = {
                'results': [],
                'total_credits': 0,
                'weighted_points': 0
            }
            
        semesters_data[sem]['results'].append({
            'subject_code': r.subject.code,
            'subject_name': r.subject.name,
            'marks_obtained': r.marks_obtained,
            'max_marks': r.max_marks,
            'percentage': round(percentage, 2),
            'credits': r.credits,
            'grade': grade,
            'grade_point': gp
        })
        semesters_data[sem]['total_credits'] += r.credits
        semesters_data[sem]['weighted_points'] += gp * r.credits
        
    total_gpa_credits = 0
    total_gpa_weighted_points = 0
    for sem, data in semesters_data.items():
        sgpa = (data['weighted_points'] / data['total_credits']) if data['total_credits'] > 0 else 0.0
        data['sgpa'] = round(sgpa, 2)
        total_gpa_credits += data['total_credits']
        total_gpa_weighted_points += data['weighted_points']
        
    cgpa = (total_gpa_weighted_points / total_gpa_credits) if total_gpa_credits > 0 else 0.0
    cgpa = round(cgpa, 2)
    
    sorted_semesters = sorted(semesters_data.keys())
    
    return render_template(
        'student/print_results.html',
        student=student,
        semesters_data=semesters_data,
        sorted_semesters=sorted_semesters,
        cgpa=cgpa
    )

@student_bp.route('/attendance')
@role_required(['student'])
def attendance():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    subjects = Subject.query.filter_by(course_id=student.course_id).all()
    
    subject_attendance = []
    total_present = 0
    total_sessions = 0
    
    for sub in subjects:
        pres = Attendance.query.filter_by(student_id=student.id, subject_id=sub.id, status='Present').count()
        tot = Attendance.query.filter_by(student_id=student.id, subject_id=sub.id).count()
        rate = (pres / tot * 100) if tot > 0 else 100.0
        
        subject_attendance.append({
            'subject': sub,
            'present': pres,
            'total': tot,
            'rate': round(rate, 1)
        })
        total_present += pres
        total_sessions += tot
        
    overall_attendance = (total_present / total_sessions * 100) if total_sessions > 0 else 100.0
    
    attendance_logs = Attendance.query.filter_by(student_id=student.id).order_by(Attendance.date.desc()).all()
    
    return render_template(
        'student/attendance.html',
        student=student,
        subject_attendance=subject_attendance,
        overall_attendance=round(overall_attendance, 1),
        attendance_logs=attendance_logs
    )

@student_bp.route('/attendance/download')
@role_required(['student'])
def download_attendance():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow(['Date', 'Subject Code', 'Subject Name', 'Status'])
    
    logs = Attendance.query.filter_by(student_id=student.id).order_by(Attendance.date.desc()).all()
    for log in logs:
        cw.writerow([log.date.strftime('%Y-%m-%d'), log.subject.code, log.subject.name, log.status])
        
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = f"attachment; filename=attendance_logs_{student.roll_no}.csv"
    output.headers["Content-type"] = "text/csv"
    return output

@student_bp.route('/leaves', methods=['GET', 'POST'])
@role_required(['student'])
def leaves():
    user_id = session.get('user_id')
    user = User.query.get_or_404(user_id)
    
    if request.method == 'POST':
        leave_type = request.form.get('leave_type').strip()
        start_date_str = request.form.get('start_date')
        end_date_str = request.form.get('end_date')
        reason = request.form.get('reason').strip()
        
        if not leave_type or not start_date_str or not end_date_str or not reason:
            flash('All fields are required.', 'danger')
            return redirect(url_for('student.leaves'))
            
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
        end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
        
        if start_date > end_date:
            flash('Start date cannot be after end date.', 'danger')
            return redirect(url_for('student.leaves'))
            
        new_app = LeaveApplication(
            user_id=user_id,
            leave_type=leave_type,
            start_date=start_date,
            end_date=end_date,
            reason=reason,
            status='Pending'
        )
        db.session.add(new_app)
        db.session.commit()
        
        flash('Leave application submitted successfully. Pending admin approval.', 'success')
        return redirect(url_for('student.leaves'))
        
    applications = LeaveApplication.query.filter_by(user_id=user_id).order_by(LeaveApplication.applied_at.desc()).all()
    return render_template(
        'student/leaves.html',
        applications=applications
    )

@student_bp.route('/assessment-analytics')
@role_required(['student'])
def assessment_analytics():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    subjects = Subject.query.filter_by(course_id=student.course_id).all()
    
    unit_rows = []
    
    total_pre_pct = 0.0
    pre_count = 0
    total_post_pct = 0.0
    post_count = 0
    total_gain = 0.0
    gain_count = 0
    
    chart_labels = []
    chart_pre_scores = []
    chart_post_scores = []
    chart_gain_scores = []
    
    for sub in subjects:
        units = get_units_for_subject(sub.code)
        for u in units:
            unit_num = u['unit_number']
            unit_title = u['title']
            
            pre_test = TestAssessment.query.filter_by(
                student_id=student.id,
                subject_id=sub.id,
                unit_number=unit_num,
                test_type='pre-test'
            ).order_by(TestAssessment.submitted_at.desc()).first()
            
            post_test = TestAssessment.query.filter_by(
                student_id=student.id,
                subject_id=sub.id,
                unit_number=unit_num,
                test_type='post-test'
            ).order_by(TestAssessment.submitted_at.desc()).first()
            
            pre_pct = pre_test.percentage if pre_test else None
            post_pct = post_test.percentage if post_test else None
            
            if pre_pct is not None:
                total_pre_pct += pre_pct
                pre_count += 1
                
            if post_pct is not None:
                total_post_pct += post_pct
                post_count += 1
                
            norm_gain = None
            gain_label = "Pending Post-Test" if pre_pct is not None else "Not Attempted"
            badge_class = "secondary"
            abs_gain = None
            
            if pre_pct is not None and post_pct is not None:
                norm_gain, gain_label, badge_class, abs_gain = calculate_normalized_gain(pre_pct, post_pct)
                total_gain += norm_gain
                gain_count += 1
                
            unit_short_code = f"{sub.code} U{unit_num}"
            chart_labels.append(unit_short_code)
            chart_pre_scores.append(round(pre_pct, 1) if pre_pct is not None else 0.0)
            chart_post_scores.append(round(post_pct, 1) if post_pct is not None else 0.0)
            chart_gain_scores.append(round(norm_gain * 100, 1) if norm_gain is not None else 0.0)
            
            unit_rows.append({
                'subject': sub,
                'unit_number': unit_num,
                'unit_title': unit_title,
                'pre_test': pre_test,
                'post_test': post_test,
                'pre_pct': pre_pct,
                'post_pct': post_pct,
                'abs_gain': abs_gain,
                'norm_gain': norm_gain,
                'gain_label': gain_label,
                'badge_class': badge_class
            })
            
    avg_pre = round(total_pre_pct / pre_count, 1) if pre_count > 0 else 0.0
    avg_post = round(total_post_pct / post_count, 1) if post_count > 0 else 0.0
    avg_norm_gain = round(total_gain / gain_count, 3) if gain_count > 0 else 0.0
    
    if avg_norm_gain >= 0.70:
        overall_gain_badge = "High Gain Cohort (Exemplary)"
        overall_gain_class = "success"
    elif avg_norm_gain >= 0.30:
        overall_gain_badge = "Medium Gain (Satisfactory)"
        overall_gain_class = "indigo"
    elif gain_count > 0:
        overall_gain_badge = "Low Gain (Needs Attention)"
        overall_gain_class = "warning"
    else:
        overall_gain_badge = "Assessments in Progress"
        overall_gain_class = "secondary"
        
    overall_mastery, mastery_badge_class = determine_mastery_level(avg_post if post_count > 0 else avg_pre)
    
    return render_template(
        'student/assessment_analytics.html',
        student=student,
        unit_rows=unit_rows,
        avg_pre=avg_pre,
        avg_post=avg_post,
        avg_norm_gain=avg_norm_gain,
        overall_gain_badge=overall_gain_badge,
        overall_gain_class=overall_gain_class,
        overall_mastery=overall_mastery,
        mastery_badge_class=mastery_badge_class,
        pre_count=pre_count,
        post_count=post_count,
        chart_labels=chart_labels,
        chart_pre_scores=chart_pre_scores,
        chart_post_scores=chart_post_scores,
        chart_gain_scores=chart_gain_scores
    )

@student_bp.route('/test/<int:subject_id>/<int:unit_number>/<string:test_type>', methods=['GET', 'POST'])
@role_required(['student'])
def take_test(subject_id, unit_number, test_type):
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    subject = Subject.query.get_or_404(subject_id)
    if test_type not in ['pre-test', 'post-test']:
        flash('Invalid test assessment category.', 'danger')
        return redirect(url_for('student.assessment_analytics'))
        
    units = get_units_for_subject(subject.code)
    current_unit = next((u for u in units if u['unit_number'] == unit_number), None)
    unit_title = current_unit['title'] if current_unit else f"Unit {unit_number}"
    
    questions = get_questions_for_test(subject.code, unit_number, test_type)
    
    existing_pre = TestAssessment.query.filter_by(
        student_id=student.id,
        subject_id=subject.id,
        unit_number=unit_number,
        test_type='pre-test'
    ).first()
    
    if test_type == 'post-test' and not existing_pre:
        flash('Notice: You are recommended to take the baseline Pre-Test before completing the Post-Test.', 'warning')
        
    existing_attempt = TestAssessment.query.filter_by(
        student_id=student.id,
        subject_id=subject.id,
        unit_number=unit_number,
        test_type=test_type
    ).order_by(TestAssessment.submitted_at.desc()).first()
    
    if request.method == 'POST':
        correct_count = 0
        total_questions = len(questions)
        graded_breakdown = []
        
        for q in questions:
            user_ans = request.form.get(f"q_{q['id']}", "").strip().upper()
            is_correct = (user_ans == q['answer'].upper())
            if is_correct:
                correct_count += 1
            graded_breakdown.append({
                'id': q['id'],
                'question': q['question'],
                'user_ans': user_ans if user_ans else 'Unanswered',
                'correct_ans': q['answer'],
                'is_correct': is_correct,
                'explanation': q['explanation']
            })
            
        score_per_q = 25.0 / total_questions if total_questions > 0 else 5.0
        final_score = round(correct_count * score_per_q, 1)
        percentage = round((final_score / 25.0) * 100.0, 1)
        mastery_label, _ = determine_mastery_level(percentage)
        
        if existing_attempt:
            assessment = existing_attempt
            assessment.score = final_score
            assessment.total_questions = total_questions
            assessment.percentage = percentage
            assessment.mastery_level = mastery_label
            assessment.submitted_at = datetime.utcnow()
        else:
            assessment = TestAssessment(
                student_id=student.id,
                subject_id=subject.id,
                unit_number=unit_number,
                unit_title=unit_title,
                test_type=test_type,
                score=final_score,
                total_questions=total_questions,
                percentage=percentage,
                mastery_level=mastery_label,
                submitted_at=datetime.utcnow()
            )
            db.session.add(assessment)
            
        db.session.commit()
        
        gain_info = None
        if test_type == 'post-test' and existing_pre:
            g, interp, b_class, abs_g = calculate_normalized_gain(existing_pre.percentage, percentage)
            gain_info = {
                'pre_score': existing_pre.score,
                'pre_pct': existing_pre.percentage,
                'post_score': final_score,
                'post_pct': percentage,
                'abs_gain': abs_g,
                'norm_gain': g,
                'interpretation': interp,
                'badge_class': b_class
            }
            
        flash(f"{test_type.replace('-', ' ').title()} submitted successfully! Score: {final_score}/25 ({percentage}%)", 'success')
        
        return render_template(
            'student/test_result.html',
            student=student,
            subject=subject,
            unit_number=unit_number,
            unit_title=unit_title,
            test_type=test_type,
            score=final_score,
            percentage=percentage,
            correct_count=correct_count,
            total_questions=total_questions,
            mastery_level=mastery_label,
            graded_breakdown=graded_breakdown,
            gain_info=gain_info
        )
        
    return render_template(
        'student/take_test.html',
        student=student,
        subject=subject,
        unit_number=unit_number,
        unit_title=unit_title,
        test_type=test_type,
        questions=questions,
        existing_attempt=existing_attempt
    )

@student_bp.route('/assessment-analytics/download')
@role_required(['student'])
def download_assessment_report():
    user_id = session.get('user_id')
    student = StudentProfile.query.filter_by(user_id=user_id).first()
    if not student:
        flash('Student profile not found.', 'danger')
        return redirect(url_for('auth.login'))
        
    si = StringIO()
    cw = csv.writer(si)
    cw.writerow([
        'Student USN / Roll No', 'Student Name', 'Subject Code', 'Subject Name',
        'Unit Number', 'Unit Title', 'Pre-Test Score (/25)', 'Pre-Test %',
        'Post-Test Score (/25)', 'Post-Test %', 'Absolute Gain (Δ%)',
        "Hake's Normalized Gain (g)", 'Gain Status', 'Summative Mastery Level'
    ])
    
    subjects = Subject.query.filter_by(course_id=student.course_id).all()
    for sub in subjects:
        units = get_units_for_subject(sub.code)
        for u in units:
            unit_num = u['unit_number']
            pre = TestAssessment.query.filter_by(
                student_id=student.id, subject_id=sub.id, unit_number=unit_num, test_type='pre-test'
            ).order_by(TestAssessment.submitted_at.desc()).first()
            
            post = TestAssessment.query.filter_by(
                student_id=student.id, subject_id=sub.id, unit_number=unit_num, test_type='post-test'
            ).order_by(TestAssessment.submitted_at.desc()).first()
            
            pre_score = pre.score if pre else 'N/A'
            pre_pct = pre.percentage if pre else 'N/A'
            post_score = post.score if post else 'N/A'
            post_pct = post.percentage if post else 'N/A'
            
            abs_g = 'N/A'
            norm_g = 'N/A'
            status = 'Pending'
            mastery = 'N/A'
            
            if pre and post:
                g, interp, _, abs_diff = calculate_normalized_gain(pre.percentage, post.percentage)
                abs_g = f"{abs_diff}%"
                norm_g = g
                status = interp
                mastery = post.mastery_level
            elif post:
                mastery = post.mastery_level
            elif pre:
                mastery = pre.mastery_level
                
            cw.writerow([
                student.roll_no, student.user.name, sub.code, sub.name,
                unit_num, u['title'], pre_score, pre_pct,
                post_score, post_pct, abs_g, norm_g, status, mastery
            ])
            
    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = f"attachment; filename=assessment_analytics_{student.roll_no}.csv"
    output.headers["Content-type"] = "text/csv"
    return output

