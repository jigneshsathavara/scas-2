from models.models import (
    db, User, Course, Batch, FacultyProfile, StudentProfile, Subject, 
    FeePayment, Schedule, Attendance, Mark, Result, LeaveApplication, TestAssessment
)
from datetime import datetime, date, timedelta

def seed_database(drop_first=True):
    print("Starting database seeding with comprehensive institutional dataset...")
    
    if drop_first:
        db.drop_all()
    db.create_all()
    
    if not drop_first:
        try:
            if User.query.filter_by(username='admin').first():
                print("Database already contains seed data. Skipping.")
                return
        except Exception:
            pass

    try:
        admin_user = User(
            username='admin', 
            email='admin@college.edu', 
            role='admin', 
            name='Dean System Administrator'
        )
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        db.session.flush()

        c1 = Course(
            name='Master of Computer Applications', 
            code='MCA', 
            description='Two-year post-graduate program specializing in software architecture, cloud platforms, and algorithmic computing.'
        )
        c2 = Course(
            name='Bachelor of Computer Applications', 
            code='BCA', 
            description='Three-year undergraduate foundational degree in computer science, software development, and database systems.'
        )
        c3 = Course(
            name='M.Tech in Data Science & Artificial Intelligence', 
            code='MTECH-DS', 
            description='Advanced post-graduate research degree focused on deep learning, big data architectures, and predictive analytics.'
        )
        db.session.add_all([c1, c2, c3])
        db.session.flush()

        b1 = Batch(name='MCA 2024-2026', course_id=c1.id, year=2026)
        b2 = Batch(name='MCA 2025-2027', course_id=c1.id, year=2027)
        b3 = Batch(name='BCA 2023-2026', course_id=c2.id, year=2026)
        b4 = Batch(name='MTECH-DS 2024-2026', course_id=c3.id, year=2026)
        db.session.add_all([b1, b2, b3, b4])
        db.session.flush()

        faculty_raw = [
            ('cdpatel@college.edu', 'Dr. CD Patel', 'Computer Applications', 'Professor & HOD', 'SCASFaculty123'),
            ('sanjaybhai@college.edu', 'Prof. sanjaybhai patel', 'Computer Applications', 'Associate Professor', 'SCASFaculty123'),
            ('radhika.sharma@college.edu', 'Dr. Radhika Sharma', 'Data Science & AI', 'Professor', 'SCASFaculty123'),
            ('vikram.malhotra@college.edu', 'Prof. Vikram Malhotra', 'Computer Applications', 'Assistant Professor', 'SCASFaculty123'),
            ('ananya.roy@college.edu', 'Dr. Ananya Roy', 'Cybersecurity', 'Associate Professor', 'SCASFaculty123'),
            ('rajesh.verma@college.edu', 'Prof. Rajesh Verma', 'Software Engineering', 'Assistant Professor', 'SCASFaculty123'),
            ('neha.gupta@college.edu', 'Prof. Neha Gupta', 'Computer Applications', 'Assistant Professor', 'SCASFaculty123')
        ]

        faculty_users = {}
        for email, name, dept, desig, pwd in faculty_raw:
            u = User(username=email, email=email, role='faculty', name=name)
            u.set_password(pwd)
            db.session.add(u)
            db.session.flush()
            fp = FacultyProfile(user_id=u.id, department=dept, designation=desig)
            db.session.add(fp)
            faculty_users[email] = u

        db.session.flush()

        subjects_raw = [
            ('Theory of Computation', 'MCA-104', c1.id, 'cdpatel@college.edu'),
            ('Compiler Design', 'MCA-105', c1.id, 'sanjaybhai@college.edu'),
            ('Machine Learning & Analytics', 'MCA-108', c1.id, 'radhika.sharma@college.edu'),
            ('Cloud Architecture & DevOps', 'MCA-106', c1.id, 'vikram.malhotra@college.edu'),
            ('Network Security & Crypto', 'MCA-107', c1.id, 'ananya.roy@college.edu'),
            ('Python Full Stack Web Dev', 'MCA-101', c1.id, 'rajesh.verma@college.edu'),
            ('Software Testing & QA', 'MCA-103', c1.id, 'neha.gupta@college.edu'),
            ('Enterprise Java & Spring', 'BCA-501', c2.id, 'rajesh.verma@college.edu'),
            ('Computer Networks & Routing', 'BCA-502', c2.id, 'vikram.malhotra@college.edu')
        ]

        subjects = {}
        for name, code, cid, femail in subjects_raw:
            sub = Subject(name=name, code=code, course_id=cid, faculty_id=faculty_users[femail].id)
            db.session.add(sub)
            db.session.flush()
            subjects[code] = sub

        sub_toc = subjects['MCA-104']
        sub_cd = subjects['MCA-105']
        sub_ml = subjects['MCA-108']
        sub_cloud = subjects['MCA-106']
        sub_sec = subjects['MCA-107']
        sub_web = subjects['MCA-101']
        sub_qa = subjects['MCA-103']
        sub_bca_java = subjects['BCA-501']
        sub_bca_net = subjects['BCA-502']

        students_raw = [
            ('goswami@college.edu', 'himanshu goswami', 'MCA24004', '7016429311', c1.id, b1.id, 'SCASStudent123'),
            ('sathavara@college.edu', 'jignesh sathavara', 'MCA24005', '9898510712', c1.id, b1.id, 'SCASStudent123'),
            ('aarav.mehta@college.edu', 'Aarav Mehta', 'MCA24001', '9820011223', c1.id, b1.id, 'SCASStudent123'),
            ('priya.nair@college.edu', 'Priya Nair', 'MCA24002', '9820022334', c1.id, b1.id, 'SCASStudent123'),
            ('rohan.kulkarni@college.edu', 'Rohan Kulkarni', 'MCA24003', '9820033445', c1.id, b1.id, 'SCASStudent123'),
            ('sneha.patel@college.edu', 'Sneha Patel', 'MCA24006', '9820044556', c1.id, b1.id, 'SCASStudent123'),
            ('kunal.joshi@college.edu', 'Kunal Joshi', 'MCA24007', '9820055667', c1.id, b1.id, 'SCASStudent123'),
            ('ananya.deshmukh@college.edu', 'Ananya Deshmukh', 'MCA24008', '9820066778', c1.id, b1.id, 'SCASStudent123'),
            ('aditya.sharma@college.edu', 'Aditya Sharma', 'MCA24009', '9820077889', c1.id, b1.id, 'SCASStudent123'),
            ('pooja.iyer@college.edu', 'Pooja Iyer', 'MCA24010', '9820088990', c1.id, b1.id, 'SCASStudent123'),
            ('tushar.verma@college.edu', 'Tushar Verma', 'BCA23001', '9820099001', c2.id, b3.id, 'SCASStudent123'),
            ('kavita.reddy@college.edu', 'Kavita Reddy', 'BCA23002', '9820100112', c2.id, b3.id, 'SCASStudent123')
        ]

        student_profiles = []
        for email, name, roll, phone, cid, bid, pwd in students_raw:
            u = User(username=email, email=email, role='student', name=name)
            u.set_password(pwd)
            db.session.add(u)
            db.session.flush()
            sp = StudentProfile(user_id=u.id, roll_no=roll, course_id=cid, batch_id=bid, phone=phone)
            db.session.add(sp)
            student_profiles.append(sp)

        db.session.flush()

        sp1 = student_profiles[0]
        sp2 = student_profiles[1]
        sp_mca = student_profiles[:10]
        sp_bca = student_profiles[10:]

        schedule_entries = [
            Schedule(subject_id=sub_toc.id, batch_id=b1.id, day_of_week='Monday', start_time='09:00 AM', end_time='10:15 AM', room='Room 204 (Lecture Hall A)'),
            Schedule(subject_id=sub_cd.id, batch_id=b1.id, day_of_week='Monday', start_time='10:30 AM', end_time='11:45 AM', room='Room 204 (Lecture Hall A)'),
            Schedule(subject_id=sub_ml.id, batch_id=b1.id, day_of_week='Monday', start_time='12:30 PM', end_time='01:45 PM', room='Lab 1 (AI & ML Lab)'),
            Schedule(subject_id=sub_cloud.id, batch_id=b1.id, day_of_week='Monday', start_time='02:00 PM', end_time='03:30 PM', room='Lab 2 (Cloud Computing Lab)'),
            Schedule(subject_id=sub_bca_java.id, batch_id=b3.id, day_of_week='Monday', start_time='09:30 AM', end_time='11:00 AM', room='Room 101 (Smart Seminar Hall)'),

            Schedule(subject_id=sub_web.id, batch_id=b1.id, day_of_week='Tuesday', start_time='09:00 AM', end_time='10:15 AM', room='Lab 3 (Advanced Software Lab)'),
            Schedule(subject_id=sub_qa.id, batch_id=b1.id, day_of_week='Tuesday', start_time='10:30 AM', end_time='11:45 AM', room='Room 204 (Lecture Hall A)'),
            Schedule(subject_id=sub_sec.id, batch_id=b1.id, day_of_week='Tuesday', start_time='12:30 PM', end_time='01:45 PM', room='Room 205 (Lecture Hall B)'),
            Schedule(subject_id=sub_toc.id, batch_id=b1.id, day_of_week='Tuesday', start_time='02:00 PM', end_time='03:30 PM', room='Room 204 (Lecture Hall A)'),
            Schedule(subject_id=sub_bca_net.id, batch_id=b3.id, day_of_week='Tuesday', start_time='11:00 AM', end_time='12:30 PM', room='Room 101 (Smart Seminar Hall)'),

            Schedule(subject_id=sub_cd.id, batch_id=b1.id, day_of_week='Wednesday', start_time='09:00 AM', end_time='10:15 AM', room='Room 204 (Lecture Hall A)'),
            Schedule(subject_id=sub_toc.id, batch_id=b1.id, day_of_week='Wednesday', start_time='10:30 AM', end_time='11:45 AM', room='Lab 3 (Advanced Software Lab)'),
            Schedule(subject_id=sub_cloud.id, batch_id=b1.id, day_of_week='Wednesday', start_time='12:30 PM', end_time='01:45 PM', room='Lab 2 (Cloud Computing Lab)'),
            Schedule(subject_id=sub_ml.id, batch_id=b1.id, day_of_week='Wednesday', start_time='02:00 PM', end_time='03:30 PM', room='Lab 1 (AI & ML Lab)'),
            Schedule(subject_id=sub_bca_java.id, batch_id=b3.id, day_of_week='Wednesday', start_time='09:00 AM', end_time='10:30 AM', room='Lab 3 (Advanced Software Lab)'),

            Schedule(subject_id=sub_sec.id, batch_id=b1.id, day_of_week='Thursday', start_time='09:00 AM', end_time='10:15 AM', room='Room 205 (Lecture Hall B)'),
            Schedule(subject_id=sub_web.id, batch_id=b1.id, day_of_week='Thursday', start_time='10:30 AM', end_time='11:45 AM', room='Lab 3 (Advanced Software Lab)'),
            Schedule(subject_id=sub_qa.id, batch_id=b1.id, day_of_week='Thursday', start_time='12:30 PM', end_time='01:45 PM', room='Room 204 (Lecture Hall A)'),
            Schedule(subject_id=sub_cd.id, batch_id=b1.id, day_of_week='Thursday', start_time='02:00 PM', end_time='03:30 PM', room='Room 204 (Lecture Hall A)'),
            Schedule(subject_id=sub_bca_net.id, batch_id=b3.id, day_of_week='Thursday', start_time='01:30 PM', end_time='03:00 PM', room='Room 101 (Smart Seminar Hall)'),

            Schedule(subject_id=sub_ml.id, batch_id=b1.id, day_of_week='Friday', start_time='09:00 AM', end_time='10:15 AM', room='Lab 1 (AI & ML Lab)'),
            Schedule(subject_id=sub_cloud.id, batch_id=b1.id, day_of_week='Friday', start_time='10:30 AM', end_time='11:45 AM', room='Lab 2 (Cloud Computing Lab)'),
            Schedule(subject_id=sub_toc.id, batch_id=b1.id, day_of_week='Friday', start_time='12:30 PM', end_time='01:45 PM', room='Room 204 (Lecture Hall A)'),
            Schedule(subject_id=sub_sec.id, batch_id=b1.id, day_of_week='Friday', start_time='02:00 PM', end_time='03:30 PM', room='Room 205 (Lecture Hall B)'),
            Schedule(subject_id=sub_bca_java.id, batch_id=b3.id, day_of_week='Friday', start_time='10:00 AM', end_time='11:30 AM', room='Room 101 (Smart Seminar Hall)'),

            Schedule(subject_id=sub_qa.id, batch_id=b1.id, day_of_week='Saturday', start_time='09:30 AM', end_time='11:30 AM', room='Auditorium B (Project Seminar)'),
            Schedule(subject_id=sub_web.id, batch_id=b1.id, day_of_week='Saturday', start_time='11:45 AM', end_time='01:45 PM', room='Lab 3 (Full Stack Project Lab)'),
            Schedule(subject_id=sub_bca_net.id, batch_id=b3.id, day_of_week='Saturday', start_time='09:30 AM', end_time='11:30 AM', room='Lab 2 (Networking Workshop)')
        ]
        db.session.add_all(schedule_entries)
        db.session.flush()

        base_date = date.today()
        mca_subjects = [sub_toc, sub_cd, sub_ml, sub_cloud]
        
        for days_back in range(1, 28):
            past_date = base_date - timedelta(days=days_back)
            if past_date.weekday() < 5:
                for sub in mca_subjects:
                    for idx, sp in enumerate(sp_mca):
                        if idx == 6:
                            status = 'Present' if (days_back + idx) % 3 != 0 else 'Absent'
                        elif idx in [0, 5]:
                            status = 'Present' if (days_back + idx) % 5 != 0 else 'Absent'
                        else:
                            status = 'Present' if (days_back + idx) % 12 != 0 else 'Absent'
                            
                        db.session.add(Attendance(student_id=sp.id, subject_id=sub.id, date=past_date, status=status))

        for days_back in range(1, 20):
            past_date = base_date - timedelta(days=days_back)
            if past_date.weekday() < 5:
                for b_sp in sp_bca:
                    db.session.add(Attendance(student_id=b_sp.id, subject_id=sub_bca_java.id, date=past_date, status='Present'))
                    db.session.add(Attendance(student_id=b_sp.id, subject_id=sub_bca_net.id, date=past_date, status='Present' if days_back % 7 != 0 else 'Absent'))

        cie_records = []
        score_templates = [
            (26.0, 27.5, 62.0, 19.0),
            (28.0, 29.0, 65.0, 20.0),
            (29.5, 30.0, 68.0, 20.0),
            (27.0, 28.5, 64.0, 19.5),
            (24.0, 25.0, 58.0, 17.5),
            (21.0, 22.5, 52.0, 16.0),
            (14.0, 15.5, 35.0, 12.0),
            (25.5, 26.5, 61.0, 18.0),
            (23.0, 24.5, 56.0, 17.0),
            (29.0, 29.5, 69.0, 20.0)
        ]

        for idx, sp in enumerate(sp_mca):
            m1, m2, fn, ass = score_templates[idx]
            for sub in [sub_toc, sub_cd, sub_ml]:
                cie_records.extend([
                    Mark(student_id=sp.id, subject_id=sub.id, exam_type='Midterm 1', marks_obtained=round(max(5.0, min(30.0, m1 + ((idx % 3) - 1))), 1), max_marks=30.0),
                    Mark(student_id=sp.id, subject_id=sub.id, exam_type='Midterm 2', marks_obtained=round(max(5.0, min(30.0, m2 + ((idx % 2) - 0.5))), 1), max_marks=30.0),
                    Mark(student_id=sp.id, subject_id=sub.id, exam_type='Final Exam', marks_obtained=round(max(10.0, min(70.0, fn + ((idx % 3) - 1.5))), 1), max_marks=70.0),
                    Mark(student_id=sp.id, subject_id=sub.id, exam_type='Assignment', marks_obtained=round(max(5.0, min(20.0, ass)), 1), max_marks=20.0)
                ])

        db.session.add_all(cie_records)

        results_data = []
        for idx, sp in enumerate(sp_mca):
            base_score = 85.0 if idx in [2, 9] else (54.0 if idx == 6 else (78.0 + (idx % 4)))
            results_data.extend([
                Result(student_id=sp.id, subject_id=sub_toc.id, semester=1, marks_obtained=min(100.0, base_score + 3), max_marks=100.0, credits=4),
                Result(student_id=sp.id, subject_id=sub_cd.id, semester=1, marks_obtained=min(100.0, base_score - 2), max_marks=100.0, credits=4),
                Result(student_id=sp.id, subject_id=sub_web.id, semester=1, marks_obtained=min(100.0, base_score + 5), max_marks=100.0, credits=4)
            ])

        for b_sp in sp_bca:
            results_data.extend([
                Result(student_id=b_sp.id, subject_id=sub_bca_java.id, semester=1, marks_obtained=82.0, max_marks=100.0, credits=4),
                Result(student_id=b_sp.id, subject_id=sub_bca_net.id, semester=1, marks_obtained=79.0, max_marks=100.0, credits=4)
            ])

        db.session.add_all(results_data)

        payments = [
            FeePayment(student_id=sp1.id, amount=65000.0, status='Pending', receipt_no='REC-MCA24004-TUITION'),
            FeePayment(student_id=sp2.id, amount=65000.0, status='Paid', receipt_no='REC-MCA24005-TUITION', transaction_id='TXN-984712-SUCCESS', payment_date=datetime.now()),
            FeePayment(student_id=sp_mca[2].id, amount=65000.0, status='Paid', receipt_no='REC-MCA24001-TUITION', transaction_id='TXN-110293-SUCCESS', payment_date=datetime.now() - timedelta(days=15)),
            FeePayment(student_id=sp_mca[3].id, amount=65000.0, status='Paid', receipt_no='REC-MCA24002-TUITION', transaction_id='TXN-110294-SUCCESS', payment_date=datetime.now() - timedelta(days=12)),
            FeePayment(student_id=sp_mca[6].id, amount=45000.0, status='Pending', receipt_no='REC-MCA24007-EXAM'),
            FeePayment(student_id=sp_mca[9].id, amount=65000.0, status='Paid', receipt_no='REC-MCA24010-TUITION', transaction_id='TXN-110299-SUCCESS', payment_date=datetime.now() - timedelta(days=10))
        ]
        db.session.add_all(payments)

        leaves = [
            LeaveApplication(
                user_id=sp1.user_id,
                leave_type='Sick Leave',
                start_date=date.today() + timedelta(days=1),
                end_date=date.today() + timedelta(days=2),
                reason='Medical consultation and dental treatment with doctor recommendation.',
                status='Pending'
            ),
            LeaveApplication(
                user_id=sp2.user_id,
                leave_type='Duty Leave (On-Duty)',
                start_date=date.today() - timedelta(days=5),
                end_date=date.today() - timedelta(days=3),
                reason='Represented the institution at the National Inter-Collegiate Hackathon 2026.',
                status='Approved'
            ),
            LeaveApplication(
                user_id=sp_mca[6].user_id,
                leave_type='Casual Leave',
                start_date=date.today() - timedelta(days=10),
                end_date=date.today() - timedelta(days=8),
                reason='Family function in hometown.',
                status='Rejected'
            ),
            LeaveApplication(
                user_id=faculty_users['vikram.malhotra@college.edu'].id,
                leave_type='Academic Duty Leave',
                start_date=date.today() + timedelta(days=4),
                end_date=date.today() + timedelta(days=5),
                reason='Keynote paper presentation at IEEE International Cloud Symposium.',
                status='Approved'
            )
        ]
        db.session.add_all(leaves)

        assessments_data = [
            TestAssessment(
                student_id=sp1.id, subject_id=sub_toc.id, unit_number=1,
                unit_title='Unit 1: Finite Automata & Regular Expressions',
                test_type='pre-test', score=12.0, total_questions=25, percentage=48.0,
                mastery_level='Novice (Remedial Needed)', submitted_at=datetime.now() - timedelta(days=14)
            ),
            TestAssessment(
                student_id=sp1.id, subject_id=sub_toc.id, unit_number=1,
                unit_title='Unit 1: Finite Automata & Regular Expressions',
                test_type='post-test', score=22.0, total_questions=25, percentage=88.0,
                mastery_level='Mastery (Exemplary)', submitted_at=datetime.now() - timedelta(days=7)
            ),
            TestAssessment(
                student_id=sp1.id, subject_id=sub_toc.id, unit_number=2,
                unit_title='Unit 2: Context-Free Grammars & Pushdown Automata',
                test_type='pre-test', score=14.0, total_questions=25, percentage=56.0,
                mastery_level='Developing (Competent)', submitted_at=datetime.now() - timedelta(days=6)
            ),
            TestAssessment(
                student_id=sp1.id, subject_id=sub_toc.id, unit_number=2,
                unit_title='Unit 2: Context-Free Grammars & Pushdown Automata',
                test_type='post-test', score=21.0, total_questions=25, percentage=84.0,
                mastery_level='Proficient (Advanced)', submitted_at=datetime.now() - timedelta(days=2)
            ),
            TestAssessment(
                student_id=sp1.id, subject_id=sub_cd.id, unit_number=1,
                unit_title='Unit 1: Lexical Analysis & Tokenization',
                test_type='pre-test', score=10.0, total_questions=25, percentage=40.0,
                mastery_level='Novice (Remedial Needed)', submitted_at=datetime.now() - timedelta(days=10)
            ),
            TestAssessment(
                student_id=sp1.id, subject_id=sub_cd.id, unit_number=1,
                unit_title='Unit 1: Lexical Analysis & Tokenization',
                test_type='post-test', score=20.0, total_questions=25, percentage=80.0,
                mastery_level='Proficient (Advanced)', submitted_at=datetime.now() - timedelta(days=3)
            ),

            TestAssessment(
                student_id=sp2.id, subject_id=sub_toc.id, unit_number=1,
                unit_title='Unit 1: Finite Automata & Regular Expressions',
                test_type='pre-test', score=16.0, total_questions=25, percentage=64.0,
                mastery_level='Developing (Competent)', submitted_at=datetime.now() - timedelta(days=14)
            ),
            TestAssessment(
                student_id=sp2.id, subject_id=sub_toc.id, unit_number=1,
                unit_title='Unit 1: Finite Automata & Regular Expressions',
                test_type='post-test', score=24.0, total_questions=25, percentage=96.0,
                mastery_level='Mastery (Exemplary)', submitted_at=datetime.now() - timedelta(days=7)
            ),
            TestAssessment(
                student_id=sp2.id, subject_id=sub_toc.id, unit_number=2,
                unit_title='Unit 2: Context-Free Grammars & Pushdown Automata',
                test_type='pre-test', score=15.0, total_questions=25, percentage=60.0,
                mastery_level='Developing (Competent)', submitted_at=datetime.now() - timedelta(days=6)
            ),
            TestAssessment(
                student_id=sp2.id, subject_id=sub_toc.id, unit_number=2,
                unit_title='Unit 2: Context-Free Grammars & Pushdown Automata',
                test_type='post-test', score=22.5, total_questions=25, percentage=90.0,
                mastery_level='Mastery (Exemplary)', submitted_at=datetime.now() - timedelta(days=2)
            ),
            TestAssessment(
                student_id=sp2.id, subject_id=sub_cd.id, unit_number=1,
                unit_title='Unit 1: Lexical Analysis & Tokenization',
                test_type='pre-test', score=11.0, total_questions=25, percentage=44.0,
                mastery_level='Novice (Remedial Needed)', submitted_at=datetime.now() - timedelta(days=10)
            ),
            TestAssessment(
                student_id=sp2.id, subject_id=sub_cd.id, unit_number=1,
                unit_title='Unit 1: Lexical Analysis & Tokenization',
                test_type='post-test', score=19.5, total_questions=25, percentage=78.0,
                mastery_level='Proficient (Advanced)', submitted_at=datetime.now() - timedelta(days=3)
            ),

            TestAssessment(
                student_id=sp_mca[2].id, subject_id=sub_toc.id, unit_number=1,
                unit_title='Unit 1: Finite Automata & Regular Expressions',
                test_type='pre-test', score=18.0, total_questions=25, percentage=72.0,
                mastery_level='Proficient (Advanced)', submitted_at=datetime.now() - timedelta(days=14)
            ),
            TestAssessment(
                student_id=sp_mca[2].id, subject_id=sub_toc.id, unit_number=1,
                unit_title='Unit 1: Finite Automata & Regular Expressions',
                test_type='post-test', score=24.5, total_questions=25, percentage=98.0,
                mastery_level='Mastery (Exemplary)', submitted_at=datetime.now() - timedelta(days=7)
            ),

            TestAssessment(
                student_id=sp_mca[6].id, subject_id=sub_toc.id, unit_number=1,
                unit_title='Unit 1: Finite Automata & Regular Expressions',
                test_type='pre-test', score=8.0, total_questions=25, percentage=32.0,
                mastery_level='Novice (Remedial Needed)', submitted_at=datetime.now() - timedelta(days=14)
            ),
            TestAssessment(
                student_id=sp_mca[6].id, subject_id=sub_toc.id, unit_number=1,
                unit_title='Unit 1: Finite Automata & Regular Expressions',
                test_type='post-test', score=11.0, total_questions=25, percentage=44.0,
                mastery_level='Novice (Remedial Needed)', submitted_at=datetime.now() - timedelta(days=7)
            )
        ]
        db.session.add_all(assessments_data)

        db.session.commit()
        print("Database seeding completed successfully! Populated:")
        print("  - 3 Degree Programs & 4 Academic Batches")
        print("  - 7 Faculty Members with Specialized Profiles")
        print("  - 9 Curriculum Course Subjects")
        print("  - 12 Enrolled Student Profiles (MCA & BCA cohorts)")
        print("  - 28 Weekly Lecture Timetable Schedules across Rooms & Labs (Mon-Sat)")
        print("  - 800+ Historical Daily Attendance Logs")
        print("  - 120+ Continuous Internal Evaluation (CIE) Marks")
        print("  - 34 Semester Results & Transcripts")
        print("  - 6 Fee Ledgers & Payments (Paid & Pending)")
        print("  - 4 Institutional Leave Applications")
        print("  - 16 Pre-Test & Post-Test Unit Assessments")
    except Exception as e:
        db.session.rollback()
        print(f"Error during database seeding: {e}")
        raise e

if __name__ == '__main__':
    from app import app
    with app.app_context():
        seed_database(drop_first=True)
