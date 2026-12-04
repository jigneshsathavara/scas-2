import unittest
from app import create_app
from models.models import db, User, StudentProfile, FacultyProfile, Subject, Result, Attendance, TestAssessment
from assessment_data import calculate_normalized_gain, determine_mastery_level
from datetime import date

class TestCollegeAnalyticsSystem(unittest.TestCase):
    
    def setUp(self):
        self.app = create_app({
            'TESTING': True,
            'WTF_CSRF_ENABLED': False,
            'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:'
        })
        self.client = self.app.test_client()
        
        self.app_context = self.app.app_context()
        self.app_context.push()
        
        from seed import seed_database
        seed_database()
        
    def tearDown(self):
        db.session.remove()
        self.app_context.pop()

    def test_unauthenticated_redirection(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/auth/login', response.headers['Location'])
        
        response_admin = self.client.get('/admin/dashboard')
        self.assertEqual(response_admin.status_code, 302)
        
        response_fac = self.client.get('/faculty/dashboard')
        self.assertEqual(response_fac.status_code, 302)
        
        response_stud = self.client.get('/student/dashboard')
        self.assertEqual(response_stud.status_code, 302)

    def test_database_records_seeded(self):
        admin_user = User.query.filter_by(username='admin').first()
        self.assertIsNotNone(admin_user)
        self.assertEqual(admin_user.role, 'admin')
        
        faculty_count = User.query.filter_by(role='faculty').count()
        self.assertEqual(faculty_count, 7)
        
        student_count = User.query.filter_by(role='student').count()
        self.assertEqual(student_count, 12)

    def test_login_by_email_and_username(self):
        user = User(username='teststudent', email='teststudent@college.edu', role='student', name='Test Student')
        user.set_password('student123')
        db.session.add(user)
        db.session.commit()
        
        try:
            response_user = self.client.post('/auth/login', data={
                'username': 'teststudent',
                'password': 'student123'
            })
            self.assertEqual(response_user.status_code, 302)
            self.assertIn('/student/dashboard', response_user.headers['Location'])
            
            self.client.get('/auth/logout')
            
            response_email = self.client.post('/auth/login', data={
                'username': 'teststudent@college.edu',
                'password': 'student123'
            })
            self.assertEqual(response_email.status_code, 302)
            self.assertIn('/student/dashboard', response_email.headers['Location'])
        finally:
            db.session.delete(user)
            db.session.commit()

    def test_admin_manual_user_creation_sends_email(self):
        self.client.post('/auth/login', data={
            'username': 'admin',
            'password': 'admin123'
        })
        
        import os
        from email_utils import LOG_FILE
        initial_log_content = ""
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, 'r', encoding='utf-8') as f:
                initial_log_content = f.read()
                
        response = self.client.post('/admin/users', data={
            'action': 'create',
            'username': 'testmanstudent',
            'name': 'Test Manual Student',
            'email': 'testmanstudent@college.edu',
            'password': 'tempPass123',
            'role': 'student',
            'roll_no': 'ROLL-TEST-MAN',
            'batch_id': 1,
            'course_id': 1,
            'phone': '9999999999'
        }, follow_redirects=True)
        
        self.assertIn(b'Successfully created student user: Test Manual Student', response.data)
        
        self.assertTrue(os.path.exists(LOG_FILE))
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            new_log_content = f.read()
            
        added_content = new_log_content[len(initial_log_content):]
        
        self.assertIn('To: testmanstudent@college.edu (Test Manual Student)', added_content)
        self.assertIn('👉 Login ID (Email): testmanstudent@college.edu', added_content)
        self.assertIn('👉 Password: tempPass123', added_content)
        self.assertIn('⚠️ IMPORTANT NOTICE: This is a default/temporary password.', added_content)
        self.assertIn('For security reasons, you are kindly requested to log in and change your password immediately.', added_content)
        
        user = User.query.filter_by(username='testmanstudent').first()
        if user:
            db.session.delete(user)
            db.session.commit()

    def test_change_password(self):
        user = User(username='pwstudent', email='pwstudent@college.edu', role='student', name='PW Test Student')
        user.set_password('oldpass123')
        db.session.add(user)
        db.session.flush()
        
        profile = StudentProfile(user_id=user.id, roll_no='ROLL-PW-TEST', batch_id=1, course_id=1)
        db.session.add(profile)
        db.session.commit()
        
        try:
            self.client.post('/auth/login', data={
                'username': 'pwstudent',
                'password': 'oldpass123'
            })
            
            response = self.client.post('/auth/change-password', data={
                'current_password': 'oldpass123',
                'new_password': 'newpass123',
                'confirm_password': 'newpass123'
            }, follow_redirects=True)
            
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Your password has been changed successfully.', response.data)
            
            db.session.expire(user)
            db.session.refresh(user)
            self.assertTrue(user.check_password('newpass123'))
            self.assertFalse(user.check_password('oldpass123'))
        finally:
            db.session.delete(user)
            db.session.commit()

    def test_forgot_password_flow(self):
        user = User(username='resetstudent', email='resetstudent@college.edu', role='student', name='Reset Test Student')
        user.set_password('oldpass123')
        db.session.add(user)
        db.session.commit()
        
        try:
            import os
            from email_utils import LOG_FILE
            initial_log_content = ""
            if os.path.exists(LOG_FILE):
                with open(LOG_FILE, 'r', encoding='utf-8') as f:
                    initial_log_content = f.read()
            
            response = self.client.post('/auth/forgot-password', data={
                'email': 'resetstudent@college.edu'
            }, follow_redirects=True)
            self.assertIn(b'A password reset link has been sent to your email. Check sent_emails.log!', response.data)
            
            self.assertTrue(os.path.exists(LOG_FILE))
            with open(LOG_FILE, 'r', encoding='utf-8') as f:
                new_log_content = f.read()
                
            added_content = new_log_content[len(initial_log_content):]
            self.assertIn('To: resetstudent@college.edu (Reset Test Student)', added_content)
            self.assertIn('👉 Reset Password Link:', added_content)
            
            import re
            link_match = re.search(r'👉 Reset Password Link:\s*(https?://[^\s\n]+)', added_content)
            self.assertIsNotNone(link_match, "Reset password link not found in email log")
            reset_link = link_match.group(1)
            
            parsed_path = '/' + reset_link.split('/', 3)[3]
            
            get_response = self.client.get(parsed_path)
            self.assertEqual(get_response.status_code, 200)
            self.assertIn(b'Reset Password', get_response.data)
            self.assertIn(b'New Password', get_response.data)
            
            post_response = self.client.post(parsed_path, data={
                'new_password': 'newpassword123',
                'confirm_password': 'newpassword123'
            }, follow_redirects=True)
            self.assertIn(b'Your password has been reset successfully. Please log in.', post_response.data)
            
            db.session.expire(user)
            db.session.refresh(user)
            self.assertTrue(user.check_password('newpassword123'))
            self.assertFalse(user.check_password('oldpass123'))
            
            login_response = self.client.post('/auth/login', data={
                'username': 'resetstudent',
                'password': 'newpassword123'
            })
            self.assertEqual(login_response.status_code, 302)
            self.assertIn('/student/dashboard', login_response.headers['Location'])
            
        finally:
            db.session.delete(user)
            db.session.commit()

    def test_upload_subjects_csv(self):
        self.client.post('/auth/login', data={
            'username': 'admin',
            'password': 'admin123'
        })
        
        faculty_user = User(username='testfac', email='testfac@college.edu', role='faculty', name='Test Faculty')
        faculty_user.set_password('fac123')
        db.session.add(faculty_user)
        db.session.flush()
        
        profile = FacultyProfile(user_id=faculty_user.id, department='Computer Applications', designation='Professor')
        db.session.add(profile)
        db.session.commit()
        
        try:
            import io
            csv_data = (
                "subject_code,subject_name,course_code,faculty_email\n"
                "MCA-801,Advanced AI and Agents,MCA,testfac@college.edu\n"
            )
            
            response = self.client.post('/admin/courses/upload/subjects', data={
                'file': (io.BytesIO(csv_data.encode('utf-8')), 'subjects.csv')
            }, content_type='multipart/form-data', follow_redirects=True)
            
            self.assertIn(b'Subjects CSV Upload complete! Imported/Updated: 1, Skipped: 0.', response.data)
            
            subject = Subject.query.filter_by(code='MCA-801').first()
            self.assertIsNotNone(subject)
            self.assertEqual(subject.name, 'Advanced AI and Agents')
            self.assertEqual(subject.faculty_id, faculty_user.id)
            
        finally:
            subject = Subject.query.filter_by(code='MCA-801').first()
            if subject:
                db.session.delete(subject)
            db.session.delete(faculty_user)
            db.session.commit()

    def test_upload_subjects_csv_missing_faculty(self):
        self.client.post('/auth/login', data={
            'username': 'admin',
            'password': 'admin123'
        })
        
        import io
        csv_data = (
            "subject_code,subject_name,course_code,faculty_email\n"
            "MCA-999,Quantum Computing,MCA,nonexistent_fac@college.edu\n"
        )
        
        response = self.client.post('/admin/courses/upload/subjects', data={
            'file': (io.BytesIO(csv_data.encode('utf-8')), 'subjects.csv')
        }, content_type='multipart/form-data', follow_redirects=True)
        
        self.assertIn(b'Warning: The following faculty emails do not exist: nonexistent_fac@college.edu.', response.data)
        
        subject = Subject.query.filter_by(code='MCA-999').first()
        self.assertIsNone(subject)

    def test_results_system_flow(self):
        self.client.post('/auth/login', data={
            'username': 'admin',
            'password': 'admin123'
        })
        
        student_user = User(username='testgpa', email='testgpa@college.edu', role='student', name='GPA Test Student')
        student_user.set_password('student123')
        db.session.add(student_user)
        db.session.flush()
        
        student_profile = StudentProfile(user_id=student_user.id, roll_no='MCA-TEST-GPA', course_id=1, batch_id=1)
        db.session.add(student_profile)
        
        faculty_user = User(username='testfac2', email='testfac2@college.edu', role='faculty', name='Test Faculty Two')
        faculty_user.set_password('fac123')
        db.session.add(faculty_user)
        db.session.flush()
        
        profile = FacultyProfile(user_id=faculty_user.id, department='Computer Applications', designation='Professor')
        db.session.add(profile)
        db.session.flush()
        
        sub1 = Subject(name='Subject 1', code='MCA-901', course_id=1, faculty_id=faculty_user.id)
        sub2 = Subject(name='Subject 2', code='MCA-902', course_id=1, faculty_id=faculty_user.id)
        db.session.add_all([sub1, sub2])
        db.session.commit()
        
        try:
            import io
            csv_data = (
                "roll_no,student_name,semester,sub1_code,sub1_marks,sub1_max,sub1_credits,sub2_code,sub2_marks,sub2_max,sub2_credits\n"
                "MCA-TEST-GPA,GPA Test Student,1,MCA-901,85,100,4,MCA-902,72,100,4\n"
            )
            
            upload_response = self.client.post('/admin/results/upload', data={
                'file': (io.BytesIO(csv_data.encode('utf-8')), 'results.csv')
            }, content_type='multipart/form-data', follow_redirects=True)
            
            self.assertIn(b'Results CSV Upload complete! Imported/Updated: 2 subject grades, Skipped/Invalid entries: 0.', upload_response.data)
            
            res1 = Result.query.filter_by(student_id=student_profile.id, subject_id=sub1.id).first()
            self.assertIsNotNone(res1)
            self.assertEqual(res1.marks_obtained, 85.0)
            self.assertEqual(res1.semester, 1)
            
            self.client.get('/auth/logout')
            self.client.post('/auth/login', data={
                'username': 'testgpa',
                'password': 'student123'
            })
            
            results_response = self.client.get('/student/results')
            self.assertEqual(results_response.status_code, 200)
            self.assertIn(b'SGPA: 8.5', results_response.data)
            self.assertIn(b'8.5 / 10.00', results_response.data)
            
            download_response = self.client.get('/student/results/download')
            self.assertEqual(download_response.status_code, 200)
            self.assertEqual(download_response.headers['Content-Type'], 'text/csv')
            self.assertIn(b'MCA-901', download_response.data)
            self.assertIn(b'MCA-902', download_response.data)
            
        finally:
            Result.query.filter_by(student_id=student_profile.id).delete()
            db.session.delete(sub1)
            db.session.delete(sub2)
            db.session.delete(student_user)
            db.session.delete(faculty_user)
            db.session.commit()

    def test_attendance_management_flow(self):
        self.client.post('/auth/login', data={
            'username': 'admin',
            'password': 'admin123'
        })
        
        response = self.client.get('/admin/attendance?subject_id=1&batch_id=1&date=2026-08-08')
        self.assertEqual(response.status_code, 200)
        
        response_post = self.client.post('/admin/attendance', data={
            'subject_id': 1,
            'batch_id': 1,
            'date': '2026-08-08',
            'status_1': 'on'
        }, follow_redirects=True)
        self.assertIn(b'Attendance recorded for date: 2026-08-08', response_post.data)
        
        att = Attendance.query.filter_by(student_id=1, subject_id=1, date=date(2026, 8, 8)).first()
        self.assertIsNotNone(att)
        self.assertEqual(att.status, 'Present')
        
        self.client.get('/auth/logout')
        self.client.post('/auth/login', data={
            'username': 'goswami@college.edu',
            'password': 'SCASStudent123'
        })
        
        student_response = self.client.get('/student/attendance')
        self.assertEqual(student_response.status_code, 200)
        self.assertIn(b'My Attendance Registry', student_response.data)
        self.assertIn(b'Overall Attendance Rate', student_response.data)
        
        download_response = self.client.get('/student/attendance/download')
        self.assertEqual(download_response.status_code, 200)
        self.assertEqual(download_response.headers['Content-Type'], 'text/csv')
        self.assertIn(b'Date,Subject Code,Subject Name,Status', download_response.data)
        self.assertIn(b'2026-08-08', download_response.data)
        
        Attendance.query.filter_by(student_id=1, subject_id=1, date=date(2026, 8, 8)).delete()
        db.session.commit()

    def test_pre_post_assessment_analytics_and_gain_calculation(self):
        g_high, interp_high, badge_high, abs_high = calculate_normalized_gain(48.0, 88.0)
        self.assertEqual(g_high, 0.769)
        self.assertEqual(interp_high, "High Gain (Exceptional)")
        self.assertEqual(abs_high, 40.0)

        g_med, interp_med, _, _ = calculate_normalized_gain(50.0, 70.0)
        self.assertEqual(g_med, 0.4)
        self.assertEqual(interp_med, "Medium Gain (Satisfactory)")

        self.client.post('/auth/login', data={
            'username': 'goswami@college.edu',
            'password': 'SCASStudent123'
        })

        response = self.client.get('/student/assessment-analytics')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Pre-Test & Post-Test Analytics', response.data)
        self.assertIn(b"Hake's Normalized Gain", response.data)
        self.assertIn(b'Unit-Wise Pre-Test vs Post-Test Growth', response.data)

        test_get = self.client.get('/student/test/1/1/pre-test')
        self.assertEqual(test_get.status_code, 200)
        self.assertIn(b'Unit 1: Finite Automata', test_get.data)
        self.assertIn(b'Submit Pre Test', test_get.data)

        test_post = self.client.post('/student/test/1/1/pre-test', data={
            'q_1': 'A',
            'q_2': 'B',
            'q_3': 'B',
            'q_4': 'A',
            'q_5': 'C'
        })
        self.assertEqual(test_post.status_code, 200)
        self.assertIn(b'Evaluation Completed', test_post.data)
        self.assertIn(b'25.0 / 25.0', test_post.data)
        self.assertIn(b'Mastery (Exemplary)', test_post.data)

        saved_test = TestAssessment.query.filter_by(
            student_id=1, subject_id=1, unit_number=1, test_type='pre-test'
        ).first()
        self.assertIsNotNone(saved_test)
        self.assertEqual(saved_test.score, 25.0)
        self.assertEqual(saved_test.percentage, 100.0)

        csv_resp = self.client.get('/student/assessment-analytics/download')
        self.assertEqual(csv_resp.status_code, 200)
        self.assertEqual(csv_resp.headers['Content-Type'], 'text/csv')
        self.assertIn(b'Student USN / Roll No,Student Name,Subject Code', csv_resp.data)
        self.assertIn(b'MCA24004', csv_resp.data)

    def test_faculty_and_admin_assessment_analytics(self):
        self.client.post('/auth/login', data={
            'username': 'cdpatel@college.edu',
            'password': 'SCASFaculty123'
        })

        fac_resp = self.client.get('/faculty/assessment-analytics?subject_id=1&unit_number=1')
        self.assertEqual(fac_resp.status_code, 200)
        self.assertIn(b'Faculty Assessment & Learning Gain Analytics', fac_resp.data)
        self.assertIn(b'Cohort Normalized Gain', fac_resp.data)
        self.assertIn(b'Student Cohort Performance Matrix', fac_resp.data)

        record_post = self.client.post('/faculty/assessment-analytics/record', data={
            'subject_id': 1,
            'unit_number': 1,
            'test_type': 'post-test',
            'score_1': '23.5',
            'score_2': '24.5'
        }, follow_redirects=True)
        self.assertEqual(record_post.status_code, 200)
        self.assertIn(b'Successfully recorded 2 post-test scores', record_post.data)

        fac_csv = self.client.get('/faculty/assessment-analytics/download?subject_id=1&unit_number=1')
        self.assertEqual(fac_csv.status_code, 200)
        self.assertEqual(fac_csv.headers['Content-Type'], 'text/csv')
        self.assertIn(b'Student USN / Roll No,Student Name,Subject Code', fac_csv.data)

        self.client.get('/auth/logout')
        self.client.post('/auth/login', data={
            'username': 'admin',
            'password': 'admin123'
        })

        admin_resp = self.client.get('/admin/assessment-analytics')
        self.assertEqual(admin_resp.status_code, 200)
        self.assertIn(b'Institutional Curricular & Assessment Analytics', admin_resp.data)
        self.assertIn(b'Course & Subject Learning Gain Attribution', admin_resp.data)

        admin_csv = self.client.get('/admin/assessment-analytics/download')
        self.assertEqual(admin_csv.status_code, 200)
        self.assertEqual(admin_csv.headers['Content-Type'], 'text/csv')
        self.assertIn(b'Course Code,Course Name,Subject Code', admin_csv.data)

if __name__ == '__main__':
    print("Executing system verification tests...")
    unittest.main()
