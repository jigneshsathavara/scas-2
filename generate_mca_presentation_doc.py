
import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def build_academic_documentation():
    doc = docx.Document()

    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.different_first_page_header_footer = True

        header = section.header
        p_hdr = header.paragraphs[0]
        p_hdr.text = "Smart College Analytics System (SCAS)  |  MCA Semester-3 Project Documentation"
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_hdr.paragraph_format.space_after = Pt(6)
        for run in p_hdr.runs:
            run.font.name = 'Segoe UI'
            run.font.size = Pt(8.5)
            run.font.color.rgb = RGBColor(100, 116, 139)

        footer = section.footer
        p_ftr = footer.paragraphs[0]
        p_ftr.text = "A. M. Patel Institute of Computer Studies (AMPICS)  |  Ganpat University"
        p_ftr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_ftr.paragraph_format.space_before = Pt(6)
        for run in p_ftr.runs:
            run.font.name = 'Segoe UI'
            run.font.size = Pt(8.5)
            run.font.color.rgb = RGBColor(100, 116, 139)

    NAVY_PRIMARY = RGBColor(26, 54, 93)
    BLUE_ACCENT = RGBColor(49, 130, 206)
    DARK_TEXT = RGBColor(30, 41, 59)
    MUTED_TEXT = RGBColor(100, 116, 139)
    MAROON_ACCENT = RGBColor(185, 28, 28)
    GREEN_ACCENT = RGBColor(22, 163, 74)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Segoe UI'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = DARK_TEXT

    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(text)
        run.font.name = 'Segoe UI'
        run.font.size = Pt(24)
        run.font.bold = True
        run.font.color.rgb = NAVY_PRIMARY
        return p

    def add_subtitle(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(20)
        run = p.add_run(text)
        run.font.name = 'Segoe UI'
        run.font.size = Pt(13)
        run.font.italic = True
        run.font.color.rgb = BLUE_ACCENT
        return p

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(20)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Segoe UI'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = NAVY_PRIMARY
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Segoe UI'
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = BLUE_ACCENT
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Segoe UI'
        run.font.size = Pt(11.5)
        run.font.bold = True
        run.font.color.rgb = NAVY_PRIMARY
        return p

    def add_p(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = 'Segoe UI'
        run.font.size = Pt(11)
        run.font.color.rgb = DARK_TEXT
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            run_b = p.add_run(bold_prefix)
            run_b.font.name = 'Segoe UI'
            run_b.font.bold = True
            run_b.font.color.rgb = NAVY_PRIMARY
        run = p.add_run(text)
        run.font.name = 'Segoe UI'
        run.font.color.rgb = DARK_TEXT
        return p

    def add_callout(text, title="NOTE"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.27)

        shd = parse_xml(r'<w:shd {} w:fill="EBF8FF"/>'.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(shd)

        borders = parse_xml(r'''
            <w:tcBorders {} >
                <w:top w:val="none"/>
                <w:left w:val="single" w:sz="36" w:space="0" w:color="3182CE"/>
                <w:bottom w:val="none"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        '''.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(borders)

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.left_indent = Inches(0.12)
        p.paragraph_format.right_indent = Inches(0.12)

        r_t = p.add_run(f"📌 {title}: ")
        r_t.bold = True
        r_t.font.name = 'Segoe UI'
        r_t.font.size = Pt(10.5)
        r_t.font.color.rgb = BLUE_ACCENT

        r_b = p.add_run(text)
        r_b.font.name = 'Segoe UI'
        r_b.font.size = Pt(10)
        r_b.font.color.rgb = DARK_TEXT

        sp = doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(4)

    def style_table(table, col_widths, headers, data, font_size=Pt(9.0)):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        hdr_cells = table.rows[0].cells
        for i, header in enumerate(headers):
            hdr_cells[i].text = header
            hdr_cells[i].width = Inches(col_widths[i])
            shd = parse_xml(r'<w:shd {} w:fill="1A365D"/>'.format(nsdecls('w')))
            hdr_cells[i]._tc.get_or_add_tcPr().append(shd)
            p = hdr_cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            for run in p.runs:
                run.font.name = 'Segoe UI'
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.size = Pt(9.5)

        for row_idx, row_data in enumerate(data):
            row_cells = table.add_row().cells
            bg_color = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
            for col_idx, cell_value in enumerate(row_data):
                row_cells[col_idx].text = str(cell_value)
                row_cells[col_idx].width = Inches(col_widths[col_idx])
                shd = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), bg_color))
                row_cells[col_idx]._tc.get_or_add_tcPr().append(shd)
                p = row_cells[col_idx].paragraphs[0]
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after = Pt(3)
                for run in p.runs:
                    run.font.name = 'Segoe UI'
                    run.font.size = font_size
                    run.font.color.rgb = DARK_TEXT

        tblPr = table._tbl.tblPr
        borders = parse_xml(r'''
            <w:tblBorders {} >
                <w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
                <w:bottom w:val="single" w:sz="8" w:space="0" w:color="1A365D"/>
                <w:left w:val="none"/>
                <w:right w:val="none"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>
                <w:insideV w:val="none"/>
            </w:tblBorders>
        '''.format(nsdecls('w')))
        tblPr.append(borders)

        sp = doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(4)

    def add_image_figure(image_path, caption, width_inches=6.0):
        if os.path.exists(image_path):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(4)
            run = p.add_run()
            run.add_picture(image_path, width=Inches(width_inches))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(12)
            r_c = p_cap.add_run(f"Figure: {caption}")
            r_c.font.name = 'Segoe UI'
            r_c.font.size = Pt(9.0)
            r_c.font.italic = True
            r_c.font.bold = True
            r_c.font.color.rgb = MUTED_TEXT
        else:
            add_callout(f"Image resource '{image_path}' was not found on disk.", "MISSING ASSET")

    logo_path = "extracted_ppt_images/slide_1_img_3.png"
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(10)
        p_logo.paragraph_format.space_after = Pt(12)
        r_l = p_logo.add_run()
        r_l.add_picture(logo_path, width=Inches(3.2))

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(4)
    r_inst = p_inst.add_run("GANPAT UNIVERSITY\nA. M. PATEL INSTITUTE OF COMPUTER STUDIES (AMPICS)")
    r_inst.font.name = 'Segoe UI'
    r_inst.font.size = Pt(13)
    r_inst.font.bold = True
    r_inst.font.color.rgb = MAROON_ACCENT

    p_dept = doc.add_paragraph()
    p_dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dept.paragraph_format.space_after = Pt(24)
    r_dept = p_dept.add_run("DEPARTMENT OF COMPUTER SCIENCE & APPLICATIONS")
    r_dept.font.name = 'Segoe UI'
    r_dept.font.size = Pt(11)
    r_dept.font.bold = True
    r_dept.font.color.rgb = MUTED_TEXT

    p_t = doc.add_paragraph()
    p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t.paragraph_format.space_before = Pt(12)
    p_t.paragraph_format.space_after = Pt(6)
    r_t = p_t.add_run("SMART COLLEGE ANALYTICS SYSTEM\n(SCAS)")
    r_t.font.name = 'Segoe UI'
    r_t.font.size = Pt(24)
    r_t.font.bold = True
    r_t.font.color.rgb = NAVY_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(28)
    r_sub = p_sub.add_run("A Comprehensive Full-Stack Web Application & Predictive Academic Analytics Portal\nMaster of Computer Applications (MCA) — Semester III Project Report")
    r_sub.font.name = 'Segoe UI'
    r_sub.font.size = Pt(12)
    r_sub.font.italic = True
    r_sub.font.color.rgb = BLUE_ACCENT

    tbl_att = doc.add_table(rows=1, cols=2)
    tbl_att.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_left, c_right = tbl_att.cell(0, 0), tbl_att.cell(0, 1)
    c_left.width = Inches(3.13)
    c_right.width = Inches(3.14)

    p_subm = c_left.paragraphs[0]
    p_subm.paragraph_format.line_spacing = 1.15
    r = p_subm.add_run("SUBMITTED BY:\n")
    r.bold = True
    r.font.size = Pt(10.5)
    r.font.color.rgb = NAVY_PRIMARY

    r1 = p_subm.add_run("• Goswami Himanshu S.\n")
    r1.bold = True
    r1.font.size = Pt(10)
    p_subm.add_run("  Enrollment No: 25034211015\n\n")

    r2 = p_subm.add_run("• Sathavara Jignesh S.\n")
    r2.bold = True
    r2.font.size = Pt(10)
    p_subm.add_run("  Enrollment No: 25034211073\n")

    p_guid = c_right.paragraphs[0]
    p_guid.paragraph_format.line_spacing = 1.15
    r_g = p_guid.add_run("UNDER THE GUIDANCE OF:\n")
    r_g.bold = True
    r_g.font.size = Pt(10.5)
    r_g.font.color.rgb = NAVY_PRIMARY

    rg1 = p_guid.add_run("Dr. C. D. Patel\n")
    rg1.bold = True
    rg1.font.size = Pt(10)
    p_guid.add_run("Associate Professor & Project Guide\nDepartment of Computer Applications\n\n")

    rg2 = p_guid.add_run("COORDINATOR / PRINCIPAL:\n")
    rg2.bold = True
    rg2.font.size = Pt(9.5)
    rg2.font.color.rgb = NAVY_PRIMARY
    p_guid.add_run("Dr. Nirbhay Chaubey\nDean & Principal, AMPICS\n")

    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_foot.paragraph_format.space_before = Pt(36)
    r_yr = p_foot.add_run("ACADEMIC YEAR: 2025 – 2027\nMEHSANA – GANDHINAGAR HIGHWAY, GUJARAT, INDIA")
    r_yr.font.name = 'Segoe UI'
    r_yr.font.size = Pt(10)
    r_yr.font.bold = True
    r_yr.font.color.rgb = MUTED_TEXT

    doc.add_page_break()

    add_h1("CERTIFICATE OF APPROVAL")
    add_p("This is to certify that the project entitled \"Smart College Analytics System (SCAS)\" has been successfully carried out by the following students of Master of Computer Applications (MCA Semester-III) in partial fulfillment of the requirements for the award of Master of Computer Applications degree from Ganpat University during the academic term 2025–2027:")
    
    add_bullet("Goswami Himanshu S. (Enrollment No: 25034211015)", "Candidate 1: ")
    add_bullet("Sathavara Jignesh S. (Enrollment No: 25034211073)", "Candidate 2: ")
    add_p("The project represents bonafide work conducted under our supervision and meets the academic and technical standards established by the Department of Computer Science & Applications, A. M. Patel Institute of Computer Studies (AMPICS).")

    tbl_sig = doc.add_table(rows=1, cols=3)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_sig.cell(0, 0).width = Inches(2.1)
    tbl_sig.cell(0, 1).width = Inches(2.1)
    tbl_sig.cell(0, 2).width = Inches(2.1)

    p1 = tbl_sig.cell(0, 0).paragraphs[0]
    p1.paragraph_format.space_before = Pt(36)
    p1.add_run("_____________________\nDr. C. D. Patel\nInternal Project Guide").font.bold = True

    p2 = tbl_sig.cell(0, 1).paragraphs[0]
    p2.paragraph_format.space_before = Pt(36)
    p2.add_run("_____________________\nExternal Examiner\n(University Appointed)").font.bold = True

    p3 = tbl_sig.cell(0, 2).paragraphs[0]
    p3.paragraph_format.space_before = Pt(36)
    p3.add_run("_____________________\nDr. Nirbhay Chaubey\nPrincipal / Head of Dept.").font.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(18)

    add_h1("CANDIDATE DECLARATION")
    add_p("We hereby declare that the project work entitled \"Smart College Analytics System (SCAS)\" is our original work conducted at the Department of Computer Science & Applications, A. M. Patel Institute of Computer Studies, Ganpat University. This technical report has not been submitted previously to any other university or examining body for the award of any degree or diploma.")
    add_p("All sources of technical literature, documentation, and web references utilized during the research, system analysis, and full-stack implementation have been duly acknowledged.")

    tbl_s_sig = doc.add_table(rows=1, cols=2)
    tbl_s_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_s_sig.cell(0, 0).width = Inches(3.13)
    tbl_s_sig.cell(0, 1).width = Inches(3.14)

    ps1 = tbl_s_sig.cell(0, 0).paragraphs[0]
    ps1.paragraph_format.space_before = Pt(24)
    ps1.add_run("_____________________________\nGoswami Himanshu S.\n(Enrollment No: 25034211015)").font.bold = True

    ps2 = tbl_s_sig.cell(0, 1).paragraphs[0]
    ps2.paragraph_format.space_before = Pt(24)
    ps2.add_run("_____________________________\nSathavara Jignesh S.\n(Enrollment No: 25034211073)").font.bold = True

    doc.add_page_break()

    add_h1("ACKNOWLEDGEMENT")
    add_p("We express our deepest gratitude and sincere appreciation to our esteemed Project Guide, Dr. C. D. Patel (Associate Professor, Department of Computer Science & Applications), for his invaluable technical guidance, constructive insights, continuous encouragement, and patient mentorship throughout the design and software engineering lifecycle of SCAS.")
    add_p("We also extend our earnest thanks to Dr. Nirbhay Chaubey (Dean & Principal, A. M. Patel Institute of Computer Studies) for providing an inspiring academic research environment, state-of-the-art computer laboratories, and essential institutional resources.")
    add_p("Special thanks to all faculty members, lab technicians, and colleagues of the Department of Computer Applications for their timely support during user feedback and testing phases. Lastly, we express our profound gratitude to our parents and families for their unfailing encouragement, moral support, and blessings throughout our Master of Computer Applications journey.")

    add_h1("EXECUTIVE SUMMARY / ABSTRACT")
    add_p("The Smart College Analytics System (SCAS) is an enterprise-grade higher education ERP (Enterprise Resource Planning) and academic performance portal designed for modern academic institutions. It provides a multi-tenant, role-based ecosystem for Managing Administrators, Academic Faculty, and Enrolled Students.")
    add_p("Traditional higher education institutions frequently struggle with fragmented, paper-based administrative operations. Manual handling of student attendance, internal marks processing, fee tracking, and leave requests leads to significant operational bottlenecks, high calculation error rates, lack of real-time attendance warnings, delayed exam results, and paper loss.")
    add_p("SCAS bridges administrative governance, academic curriculum monitoring, real-time attendance logging, continuous internal assessments (CIE), automated SGPA/CGPA computation, fee reconciliation, and placement readiness into a unified digital platform. Engineered with a hybrid dual-architecture pattern combining a robust Python 3.12+ / Flask WSGI backend with a responsive React 19 + TypeScript SPA (and full Jinja2 full-stack template interfaces), SCAS implements predictive AI decision heuristics (45% attendance and 55% academic performance weighting) to identify students at academic risk early in the semester.")
    add_p("The database layer features a fully normalized MySQL/MariaDB relational schema (`scas_db`) comprising 13 tables with strict referential integrity and cascading deletes. Comprehensive automated verification confirms 100% test passing rates across authentication, RBAC authorization, transaction idempotency, and automated SMTP email delivery.")

    doc.add_page_break()

    add_h1("TABLE OF CONTENTS")
    toc_data = [
        ["1", "INTRODUCTION & PROJECT PROFILE", "Page 5"],
        ["", "1.1 Project Profile", "Page 5"],
        ["", "1.2 About Organization", "Page 6"],
        ["2", "SYSTEM STUDY AND ANALYSIS", "Page 7"],
        ["", "2.1 Problem Statement", "Page 7"],
        ["", "2.2 Existing System & Its Drawbacks", "Page 8"],
        ["", "2.3 Proposed System & Advantages", "Page 9"],
        ["", "2.3.1 Comparative Study: Manual System vs SCAS Platform", "Page 10"],
        ["", "2.3.2 Functional System Modules (8 Core Modules)", "Page 11"],
        ["3", "SYSTEM REQUIREMENTS & DEVELOPMENT ENVIRONMENT", "Page 14"],
        ["", "3.1 Hardware Requirements (Development & Client)", "Page 14"],
        ["", "3.2 Software Requirements", "Page 15"],
        ["", "3.3 Programming Environment (Front-End & Back-End)", "Page 16"],
        ["4", "SYSTEM DESIGN & TECHNICAL MODELING", "Page 18"],
        ["", "4.1 Project Timeline Chart (Gantt Schedule)", "Page 18"],
        ["", "4.2 Data Dictionary (13 Relational Tables)", "Page 19"],
        ["", "4.3 Entity-Relationship (ER) Diagram", "Page 26"],
        ["", "4.4 Object-Oriented Modeling (UML Diagrams)", "Page 28"],
        ["", "     4.4.1 Use Case Diagrams (General & Role-Based)", "Page 28"],
        ["", "     4.4.2 Sequence Diagram", "Page 30"],
        ["", "     4.4.3 Collaboration Diagram", "Page 31"],
        ["", "     4.4.4 Class Diagram", "Page 32"],
        ["", "     4.4.5 Activity & Architectural DFD Diagrams", "Page 33"],
        ["", "4.5 Input Design (Screenshots & Form Specifications)", "Page 35"],
        ["", "4.6 Output Design (Dashboards, Transcripts & AI Risk)", "Page 41"],
        ["5", "SYSTEM TESTING & QUALITY ASSURANCE", "Page 47"],
        ["", "5.1 Testing Methodology & Strategy", "Page 47"],
        ["", "5.2 Comprehensive Test Cases & Execution Results", "Page 48"],
        ["", "5.3 Automated Diagnostic Verification Suite", "Page 51"],
        ["6", "CONCLUSION & FUTURE ENHANCEMENTS", "Page 53"],
        ["", "6.1 Project Conclusion & Achievements", "Page 53"],
        ["", "6.2 Future Enhancements & Technological Roadmap", "Page 54"],
        ["7", "BIBLIOGRAPHY & REFERENCES", "Page 55"]
    ]
    t_toc = doc.add_table(rows=1, cols=3)
    style_table(t_toc, [0.8, 4.4, 1.07], ["No.", "Chapter / Section Heading", "Page Reference"], toc_data)

    doc.add_page_break()

    add_h1("1. INTRODUCTION & PROJECT PROFILE")
    add_p("The Smart College Analytics System (SCAS) is an enterprise-grade academic management, examination processing, and student performance analytics portal built for modern higher education institutions. The project was conceived and developed to eliminate manual inefficiencies, paper dependencies, and delayed student feedback in departmental administration.")
    add_p("Primary Goal: To replace disjointed, paper-based academic workflows with an automated, cloud-ready digital platform that empowers Students, Faculty Members, and System Administrators through synchronized role-based portals.")

    add_h2("1.1 Project Profile")
    add_p("The table below summarizes the formal project profile and operational boundaries of SCAS:")

    headers_pp = ["Project Profile Element", "Implementation Details"]
    pp_data = [
        ["Project Title", "Smart College Analytics System (SCAS)"],
        ["Project Type", "Web-Based Full-Stack Educational ERP & Predictive Analytics Application"],
        ["Academic Degree", "Master of Computer Applications (MCA) — Semester III"],
        ["Front-End Environment", "React 19, TypeScript, Tailwind CSS, Chart.js, Lucide Icons, Vite"],
        ["Back-End Environment", "Python 3.12+, Flask WSGI Framework, Flask-SQLAlchemy (ORM)"],
        ["Database System", "MySQL / MariaDB Server (localhost:3306/scas_db) & SQLite Relational Engine"],
        ["Security & Authentication", "Role-Based Access Control (RBAC), Scrypt Password Hashing, Signed Tokens"],
        ["Communication Engine", "SMTP TLS Email Dispatch (Port 587) with Transactional Mock Fallback"],
        ["Development Tools & IDE", "Visual Studio Code (VS Code), Git Version Control, Postman API Client"],
        ["Operating System", "Windows 10 / 11, Linux (Ubuntu/Debian), macOS"],
        ["Project Duration", "MCA Semester III (Academic Session 2025–2027)"],
        ["Project Guide", "Dr. C. D. Patel (Associate Professor, AMPICS)"],
        ["Coordinator / Principal", "Dr. Nirbhay Chaubey (Dean & Principal, AMPICS)"],
        ["Submitted By", "Goswami Himanshu S. (25034211015) & Sathavara Jignesh S. (25034211073)"]
    ]
    t_pp = doc.add_table(rows=1, cols=2)
    style_table(t_pp, [2.3, 3.97], headers_pp, pp_data)

    add_h2("1.2 About Organization")
    add_p("The project is developed for the Department of Computer Science & Applications under the A. M. Patel Institute of Computer Studies (AMPICS), a constituent institute of Ganpat University, Mehsana, Gujarat, India.")
    add_bullet(" Dedicated to imparting advanced computer application, software engineering, and data science education through continuous evaluation and industry alignment.", "Academic Excellence: ")
    add_bullet(" Replacing legacy manual registers, bulletin board flyers, and spreadsheet mark calculation with an automated, centralized cloud-ready institutional database.", "Digital Transformation Goal: ")
    add_bullet(" Providing students and educators with instant visibility into subject-wise attendance logs, dynamic SGPA/CGPA progression charts, and early dropout risk alerts.", "Student-Centric Analytics: ")
    add_bullet(" Integrated mock placement aptitude assessments, automated fee receipt generation, and transparent digital leave approval workflows.", "Career & Operational Focus: ")

    add_h2("1.3 Motivation & Objectives")
    add_bullet("Eliminate manual mathematical calculation errors in end-semester attendance and internal mark compilation.", "1. Operational Accuracy: ")
    add_bullet("Deliver immediate, automated low-attendance warnings (<75%) to students and guardians to prevent university exam debarment.", "2. Real-Time Alerts: ")
    add_bullet("Apply machine learning decision heuristics to identify struggling students early in the semester for timely remedial intervention.", "3. Predictive Analytics: ")
    add_bullet("Provide role-segmented digital dashboards for Administrators, Faculty Members, and Students.", "4. Multi-Tenant Role Isolation: ")

    doc.add_page_break()

    add_h1("2. SYSTEM STUDY AND ANALYSIS")

    add_h2("2.1 Problem Statement")
    add_p("Modern educational institutions face severe administrative challenges when managing high-volume student cohorts using traditional, paper-based methods. The primary bottlenecks identified during system study include:")
    add_bullet("Manual tallying in paper registers and Excel spreadsheets frequently introduces compilation errors in overall attendance and SGPA/CGPA calculations.", "1. High Calculation Error Rates: ")
    add_bullet("Faculty and administrators lack real-time visibility into students falling below the mandatory 75% attendance threshold until the end of the term, preventing proactive intervention.", "2. Absence of Real-Time Warnings: ")
    add_bullet("Internal test marks and semester exams are tabulated manually, causing prolonged delays in grade publication and feedback loops.", "3. Delayed Mark Processing: ")
    add_bullet("Tuition fee management relies on physical ledgers and standalone billing counters, leading to long student queues, lost receipts, and reconciliation discrepancies.", "4. Manual Fee Record-Keeping: ")
    add_bullet("Paper-based leave and duty requests get misplaced easily, resulting in unrecorded student absences and delayed administrative approvals.", "5. Paper-Based Leave Bottlenecks: ")
    add_bullet("Traditional academic record systems operate in complete isolation from campus recruitment drives, lacking diagnostic tools for aptitude training.", "6. Lack of Career Readiness Tools: ")

    add_h2("2.2 Existing System")
    add_p("The existing academic workflow in traditional colleges relies heavily on manual methods, physical attendance registers, isolated Microsoft Excel spreadsheets, paper notices on bulletin boards, and offline fee payment counters. There is no unified analytical workflow for student performance comparison or early dropout prevention.")

    add_h3("2.2.1 Drawbacks of the Existing System")
    add_bullet("Student personal details, attendance records, and exam scores are stored in separate departmental files, leading to conflicting records and data duplication.", "1. Data Redundancy & Inconsistency: ")
    add_bullet("Faculty members dedicate countless non-teaching hours to manually computing percentages and reconciling marks at semester end.", "2. High Administrative Overhead: ")
    add_bullet("No graphical dashboards or visual trend charts exist to track student progress over time or isolate academic vulnerabilities.", "3. Lack of Visual Analytics: ")
    add_bullet("Critical announcements, timetable changes, and examination circulars pinned to bulletin boards fail to reach students promptly.", "4. Delayed Communication: ")
    add_bullet("Complete lack of diagnostic pre-test/post-test assessments to measure learning velocity across curriculum units.", "5. No Diagnostic Evaluation Integration: ")

    add_h2("2.3 Proposed System")
    add_p("The proposed Smart College Analytics System (SCAS) introduces an automated, web-based institutional management platform with role-segmented portals for Students, Faculty, and Administrators. It automates attendance logging, continuous internal assessments (CIE), fee receipt generation, notice broadcasting, and placement readiness into a unified digital ecosystem.")

    add_h3("2.3.1 Comparison Study: Existing Manual System vs. Proposed SCAS Platform")
    add_p("Below is a detailed comparative analysis illustrating the advantages of the proposed SCAS platform over traditional manual methods:")

    headers_comp = ["Academic Workflow / Feature", "Existing Manual System", "Proposed SCAS Platform"]
    comp_data = [
        ["Attendance Tracking", "Paper registers, manual tallying at end of semester; prone to calculation errors.", "Real-time session marking with automated low-attendance warnings (<75%) and CSV export."],
        ["Mark & GPA Processing", "Manual Excel sheets, slow grade calculations, delayed transcript generation.", "Automatic SGPA/CGPA computation with dynamic Chart.js analytics graphs and print layouts."],
        ["Notice Board & Alerts", "Physical paper flyers pinned on college walls; easily ignored or missed.", "Digital Notice Board with instant pinned notices, priority tags, and SMTP email alerts."],
        ["Leave & Duty Requests", "Physical written letters submitted manually; frequent misplacement.", "Multi-tier online leave application submission and real-time faculty approval workflow."],
        ["Fee & Payment Dues", "Manual ledger books and separate offline counter queues.", "Real-time fee status tracking (Paid/Pending) with auto-generated receipt numbers and payment simulation."],
        ["Placement Preparation", "No integrated system for placement preparation or mock tests.", "Built-in mock placement aptitude test engine with instant scoreboards and speed telemetry."],
        ["User Access & Security", "Unsecured physical records accessible to unauthorized personnel.", "Role-Based Access Control (RBAC) with Scrypt password hashing and session timeout protection."],
        ["Dropout Prevention", "Purely reactive; failures noticed only after final semester results.", "Proactive AI risk model (45% attendance + 55% academic scores) flagging high-risk students early."]
    ]
    t_comp = doc.add_table(rows=1, cols=3)
    style_table(t_comp, [1.8, 2.2, 2.27], headers_comp, comp_data)

    if os.path.exists("scas_vs_old_system_infographic.png"):
        add_image_figure("scas_vs_old_system_infographic.png", "Comparative Workflow Infographic: Manual vs. Proposed SCAS System", width_inches=6.0)

    add_h2("2.3.2 Functional System Modules")
    add_p("The SCAS platform is partitioned into 8 modular subsystems, each designed with strict separation of concerns:")

    modules_detail = [
        ("1. Authentication & Security Module", "Enforces Role-Based Access Control (RBAC) via `@login_required` and `@role_required(['admin', 'faculty', 'student'])` decorators. Supports dual login via username or institutional email. Employs Scrypt password hashing (Werkzeug) and URL-safe signed reset tokens (itsdangerous) with a 1-hour expiration window."),
        ("2. Administrator Management Module", "Central executive console for full ERP control: managing courses, batches, subjects, and user accounts. Features a high-speed bulk CSV import engine with schema validation, transactional rollback, and single-click automated credential email dispatch to students and faculty."),
        ("3. Faculty Management Module", "Provides assigned educators with interactive class attendance registers, continuous marks evaluation grids (Midterm 1, Midterm 2, Assignment, Final Exam), weekly timetable scheduling, and AI-powered student risk alert monitors."),
        ("4. Student Portal Module", "Empowers students with personalized dashboards displaying overall attendance percentage gauges, cumulative CGPA, semester transcripts, today's lecture schedule, fee status alerts, and self-service password management."),
        ("5. Fee & Payment Management Module", "Simulates an online payment gateway, generates unique tamper-proof receipt numbers (`REC-XXXXX`) and transaction IDs, enforces idempotent fee clearance, and releases examination hall tickets upon payment verification."),
        ("6. Placement & Aptitude Test Module", "Provides diagnostic multiple-choice assessments (25 questions per unit) for campus recruitment readiness, real-time timer countdowns, and automated mastery level scoring ('Beginner', 'Intermediate', 'Mastered')."),
        ("7. Alert Module / Email & Notification Engine", "Dual-transport communication engine connecting to live SMTP servers (port 587 TLS) for transactional credential notices, password resets, and low-attendance warnings, with automatic fallback to transactional mock logging (`sent_emails.log`)."),
        ("8. Subject-Wise Pre-Test & Post-Test Module", "Diagnostic evaluation framework measuring student knowledge baseline prior to chapter delivery (pre-test) and retention velocity post-instruction (post-test) to quantify curriculum impact.")
    ]
    for m_title, m_desc in modules_detail:
        add_bullet(m_desc, f"{m_title}: ")

    doc.add_page_break()

    add_h1("3. SYSTEM REQUIREMENTS & DEVELOPMENT ENVIRONMENT")

    add_h2("3.1 Hardware Requirements")
    add_p("To ensure optimal performance across development, database processing, and client browser rendering, the following hardware specifications are established:")

    add_h3("3.1.1 Development Hardware Specifications")
    headers_hw = ["Component", "Minimum Requirement", "Recommended Specification"]
    hw_dev_data = [
        ["Processor (CPU)", "Intel Core i3 / AMD Ryzen 3 (2.0 GHz)", "Intel Core i5 / i7 / AMD Ryzen 5 (3.0 GHz+ multi-core)"],
        ["System Memory (RAM)", "4 GB DDR4", "8 GB – 16 GB DDR4/DDR5"],
        ["Storage (HDD/SSD)", "20 GB available disk space", "512 GB NVMe SSD for fast compilation and database I/O"],
        ["Display Monitor", "1366 x 768 Resolution", "1920 x 1080 (Full HD) Dual Monitor Display"],
        ["Network Interface", "Standard 10/100 Mbps LAN", "Gigabit Ethernet / Wi-Fi 6 for SMTP & API testing"]
    ]
    t_hw1 = doc.add_table(rows=1, cols=3)
    style_table(t_hw1, [1.8, 2.2, 2.27], headers_hw, hw_dev_data)

    add_h3("3.1.2 Client-Side Hardware Specifications")
    hw_cli_data = [
        ["Processor (CPU)", "1.5 GHz Dual Core Processor or higher", "2.0 GHz Quad Core Processor or Mobile SoC"],
        ["System Memory (RAM)", "2 GB RAM", "4 GB RAM or higher"],
        ["Client Display", "Mobile / Tablet / Laptop Screen", "Responsive display supporting 360px to 1920px widths"],
        ["Network Connectivity", "2G / 3G Mobile Internet", "Broadband Wi-Fi / 4G / 5G connection"]
    ]
    t_hw2 = doc.add_table(rows=1, cols=3)
    style_table(t_hw2, [1.8, 2.2, 2.27], headers_hw, hw_cli_data)

    add_h2("3.2 Software Requirements")
    headers_sw = ["Software Layer", "Environment / Technology", "Function / Role in SCAS"]
    sw_data = [
        ["Operating System", "Windows 10 / 11, Linux (Ubuntu 22.04+), macOS", "Host platform for web server and development tools."],
        ["Runtime Environment", "Python 3.12+ & Node.js v18+", "Execution runtimes for Flask backend and Vite React frontend."],
        ["Web Server", "Werkzeug WSGI (Dev) / Gunicorn (Prod)", "High-performance WSGI server routing HTTP requests."],
        ["Database Engine", "MySQL Server 8.0 / MariaDB 10.4 (via XAMPP)", "Primary relational database storing 13 normalized tables."],
        ["Database ORM", "Flask-SQLAlchemy 3.1.1 / SQLAlchemy 2.0.52", "Object-Relational Mapping providing clean SQL abstractions."],
        ["Analytics Libraries", "scikit-learn, pandas, numpy", "Predictive student dropout risk heuristics and data processing."],
        ["Development Tools", "VS Code, Git, Postman, Vite CLI", "Source code editing, version tracking, and API testing."],
        ["Web Browsers", "Google Chrome, Mozilla Firefox, Microsoft Edge", "Client-side rendering supporting HTML5, CSS3, and ES6+."]
    ]
    t_sw = doc.add_table(rows=1, cols=3)
    style_table(t_sw, [1.8, 2.2, 2.27], headers_sw, sw_data)

    add_h2("3.3 Programming Environment")

    add_h3("3.3.1 About Front-End Environment")
    add_bullet(" Strict static typing, modular component architecture, and responsive state management.", "React 19 & TypeScript: ")
    add_bullet(" Rapid build tool providing instant Hot Module Replacement (HMR) and optimized minified asset bundling.", "Vite Build Engine: ")
    add_bullet(" Utility-first styling framework enabling a modern dark glassmorphic design, flexible CSS grids, and mobile-responsive UI.", "Tailwind CSS: ")
    add_bullet(" Renders real-time GPA progression line graphs, attendance doughnut gauges, and mark breakdown radar charts.", "Chart.js & react-chartjs-2: ")
    add_bullet(" Clean vector iconography seamlessly embedded across all navigational sidebars, action buttons, and modal dialogs.", "Lucide Icons: ")

    add_h3("3.3.2 About Back-End Environment")
    add_bullet(" Lightweight, production-proven Python WSGI framework managing modular Blueprint controllers (`auth`, `admin`, `faculty`, `student`).", "Python 3.12 & Flask: ")
    add_bullet(" Powerful ORM mapping Python classes to MySQL tables with foreign key cascades and relational join queries.", "Flask-SQLAlchemy: ")
    add_bullet(" Relational database server providing ACID compliance, indexed foreign key lookups, and utf8mb4 multi-language storage.", "MySQL Server (MariaDB): ")
    add_bullet(" Cryptographic Scrypt password hashing preventing brute-force rainbow table attacks.", "Werkzeug Security: ")
    add_bullet(" Built-in Python `smtplib` and `email.mime` transport dispatching HTML credentials and password resets.", "SMTP Email Engine: ")

    doc.add_page_break()

    add_h1("4. SYSTEM DESIGN & TECHNICAL MODELING")

    add_h2("4.1 Project Timeline Chart (Gantt Schedule)")
    add_p("The development of the Smart College Analytics System followed a structured Agile software development lifecycle spanning 16 weeks during MCA Semester III. Key project phases included Requirements Elicitation, Relational Schema Modeling, Backend REST API Development, Frontend React/Jinja2 Integration, AI Risk Model Tuning, and Comprehensive Diagnostic Testing.")

    timeline_img = "extracted_ppt_images/slide_16_img_2.png"
    if not os.path.exists(timeline_img):
        timeline_img = "scas_timeline_chart.png"
    add_image_figure(timeline_img, "SCAS Project Development Lifecycle Timeline & Gantt Chart", width_inches=6.0)

    add_h2("4.2 Relational Data Dictionary")
    add_p("The SCAS database (`scas_db`) is architected with 13 normalized relational tables utilizing InnoDB engine constraints, foreign keys, and cascading rules. Below is the complete specification for each entity:")

    DATA_DICT_SPEC = [
        {
            "num": "4.2.1", "name": "scas_users", "img": "extracted_ppt_images/slide_17_img_2.png",
            "desc": "Stores system authentication credentials, user identity profiles, role-based access control (RBAC), and account creation timestamps for administrative, faculty, and student users.",
            "pk": "id", "fk": "None", "constraints": "username (UNIQUE, NOT NULL), email (UNIQUE, NOT NULL), password_hash (NOT NULL), role (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique internal user identifier; primary key."],
                ["2", "username", "VARCHAR(80)", "UNIQUE, NOT NULL", "System login identifier; globally unique across all roles."],
                ["3", "password_hash", "VARCHAR(255)", "NOT NULL", "Cryptographic password hash generated via Scrypt."],
                ["4", "email", "VARCHAR(120)", "UNIQUE, NOT NULL", "Primary contact email address; globally unique; used for resets."],
                ["5", "role", "VARCHAR(20)", "NOT NULL", "Role-Based Access Control enum: 'admin', 'faculty', 'student'."],
                ["6", "name", "VARCHAR(100)", "NOT NULL", "Full legal name of the user for institutional records."],
                ["7", "created_at", "DATETIME", "NOT NULL, DEFAULT NOW", "UTC timestamp recording account creation time."]
            ]
        },
        {
            "num": "4.2.2", "name": "scas_courses", "img": "extracted_ppt_images/slide_18_img_2.png",
            "desc": "Stores academic degree programs, program identification codes, and curriculum syllabus descriptions.",
            "pk": "id", "fk": "None", "constraints": "code (UNIQUE, NOT NULL), name (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique degree program identifier."],
                ["2", "name", "VARCHAR(100)", "NOT NULL", "Full academic degree name (e.g., 'Master of Computer Applications')."],
                ["3", "code", "VARCHAR(20)", "UNIQUE, NOT NULL", "Short unique institutional course code (e.g., 'MCA', 'BCA')."],
                ["4", "description", "TEXT", "NULL", "Detailed curriculum overview and program syllabus objectives."]
            ]
        },
        {
            "num": "4.2.3", "name": "scas_batches", "img": "extracted_ppt_images/slide_19_img_2.png",
            "desc": "Stores academic cohort batches, section designations, graduation calendar years, and degree program associations.",
            "pk": "id", "fk": "course_id -> scas_courses(id)", "constraints": "course_id (NOT NULL), name (NOT NULL), year (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique identifier for academic cohort batch."],
                ["2", "name", "VARCHAR(50)", "NOT NULL", "Cohort identifier name (e.g., 'MCA 2024-2026')."],
                ["3", "course_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_courses(id) ON DELETE CASCADE."],
                ["4", "year", "INT(11)", "NOT NULL", "Graduation or passing calendar year (e.g., 2026)."]
            ]
        },
        {
            "num": "4.2.4", "name": "scas_faculty_profiles", "img": "extracted_ppt_images/slide_20_img_2.png",
            "desc": "Stores faculty academic metadata, teaching departments, and institutional designations as a 1:1 extension of scas_users.",
            "pk": "id", "fk": "user_id -> scas_users(id)", "constraints": "user_id (UNIQUE, NOT NULL), department (NOT NULL), designation (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique faculty profile record identifier."],
                ["2", "user_id", "INT(11)", "FK, UNIQUE, NOT NULL", "Foreign key referencing scas_users(id) ON DELETE CASCADE."],
                ["3", "department", "VARCHAR(100)", "NOT NULL", "Academic teaching department (e.g., 'Computer Applications')."],
                ["4", "designation", "VARCHAR(100)", "NOT NULL", "Academic rank/title (e.g., 'Associate Professor', 'Professor')."]
            ]
        },
        {
            "num": "4.2.5", "name": "scas_student_profiles", "img": "extracted_ppt_images/slide_21_img_2.png",
            "desc": "Stores student enrollment profiles, university hall ticket roll numbers, cohort batch links, course allocations, and contact details.",
            "pk": "id", "fk": "user_id, batch_id, course_id", "constraints": "user_id (UNIQUE, NOT NULL), roll_no (UNIQUE, NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique student profile record identifier."],
                ["2", "user_id", "INT(11)", "FK, UNIQUE, NOT NULL", "Foreign key referencing scas_users(id) ON DELETE CASCADE."],
                ["3", "roll_no", "VARCHAR(30)", "UNIQUE, NOT NULL", "University matriculation / roll number (e.g., 'MCA24004')."],
                ["4", "batch_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_batches(id) ON DELETE CASCADE."],
                ["5", "course_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_courses(id) ON DELETE CASCADE."],
                ["6", "phone", "VARCHAR(20)", "NULL", "Student / emergency guardian contact phone number."]
            ]
        },
        {
            "num": "4.2.6", "name": "scas_subjects", "img": "extracted_ppt_images/slide_22_img_2.png",
            "desc": "Stores curriculum subjects, subject course codes, degree course mappings, and assigned faculty educator references.",
            "pk": "id", "fk": "course_id, faculty_id", "constraints": "code (UNIQUE, NOT NULL), course_id (NOT NULL), faculty_id (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique curriculum course subject identifier."],
                ["2", "name", "VARCHAR(100)", "NOT NULL", "Full academic subject title (e.g., 'Theory of Computation')."],
                ["3", "code", "VARCHAR(20)", "UNIQUE, NOT NULL", "Official subject code (e.g., 'MCA-104', 'MCA-105')."],
                ["4", "course_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_courses(id) ON DELETE CASCADE."],
                ["5", "faculty_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_users(id) (Assigned educator)."]
            ]
        },
        {
            "num": "4.2.7", "name": "scas_schedules", "img": "extracted_ppt_images/slide_23_img_2.png",
            "desc": "Stores weekly timetable lecture schedules, room allocations, days of week, and time intervals.",
            "pk": "id", "fk": "subject_id, batch_id", "constraints": "subject_id (NOT NULL), batch_id (NOT NULL), day_of_week (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique timetable slot identifier."],
                ["2", "subject_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_subjects(id) ON DELETE CASCADE."],
                ["3", "batch_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_batches(id) ON DELETE CASCADE."],
                ["4", "day_of_week", "VARCHAR(20)", "NOT NULL", "Scheduled day: 'Monday', 'Tuesday', ..., 'Friday'."],
                ["5", "start_time", "VARCHAR(10)", "NOT NULL", "Lecture commencement time (e.g., '09:00 AM')."],
                ["6", "end_time", "VARCHAR(10)", "NOT NULL", "Lecture termination time (e.g., '10:30 AM')."],
                ["7", "room", "VARCHAR(20)", "NOT NULL", "Allocated classroom / lab (e.g., 'Lab 3', 'Room 204')."]
            ]
        },
        {
            "num": "4.2.8", "name": "scas_attendance", "img": "extracted_ppt_images/slide_24_img_2.png",
            "desc": "Stores daily attendance event logs recording student presence or absence status per scheduled subject lecture.",
            "pk": "id", "fk": "student_id, subject_id", "constraints": "student_id (NOT NULL), subject_id (NOT NULL), date (NOT NULL), status (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique attendance log transaction identifier."],
                ["2", "student_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_student_profiles(id) ON DELETE CASCADE."],
                ["3", "subject_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_subjects(id) ON DELETE CASCADE."],
                ["4", "date", "DATE", "NOT NULL", "Calendar date on which attendance was recorded (YYYY-MM-DD)."],
                ["5", "status", "VARCHAR(10)", "NOT NULL", "Daily attendance status value: 'Present' or 'Absent'."]
            ]
        },
        {
            "num": "4.2.9", "name": "scas_marks", "img": "extracted_ppt_images/slide_25_img_2.png",
            "desc": "Stores continuous internal evaluations (CIE), examination classifications, scores achieved, and maximum benchmark marks.",
            "pk": "id", "fk": "student_id, subject_id", "constraints": "exam_type (NOT NULL), marks_obtained (NOT NULL), max_marks (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique internal evaluation score entry identifier."],
                ["2", "student_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_student_profiles(id) ON DELETE CASCADE."],
                ["3", "subject_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_subjects(id) ON DELETE CASCADE."],
                ["4", "exam_type", "VARCHAR(30)", "NOT NULL", "Exam type: 'Midterm 1', 'Midterm 2', 'Assignment', 'Final Exam'."],
                ["5", "marks_obtained", "FLOAT", "NOT NULL", "Numeric score achieved by student in the assessment."],
                ["6", "max_marks", "FLOAT", "NOT NULL", "Maximum benchmark marks for this examination type."]
            ]
        },
        {
            "num": "4.2.10", "name": "scas_results", "img": "extracted_ppt_images/slide_26_img_2.png",
            "desc": "Stores semester grade sheets, final aggregated scores, benchmark marks, and academic credits earned by students.",
            "pk": "id", "fk": "student_id, subject_id", "constraints": "semester (NOT NULL), marks_obtained (NOT NULL), credits (DEFAULT 4)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique semester result sheet entry identifier."],
                ["2", "student_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_student_profiles(id) ON DELETE CASCADE."],
                ["3", "subject_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_subjects(id) ON DELETE CASCADE."],
                ["4", "semester", "INT(11)", "NOT NULL", "Academic semester index (e.g., 1, 2, 3, 4 for MCA program)."],
                ["5", "marks_obtained", "FLOAT", "NOT NULL", "Final aggregate score obtained out of 100 in the semester."],
                ["6", "max_marks", "FLOAT", "NOT NULL", "Benchmark maximum aggregate marks (standard 100.0)."],
                ["7", "credits", "INT(11)", "NOT NULL, DEFAULT 4", "Academic credits assigned to this course subject (default = 4)."]
            ]
        },
        {
            "num": "4.2.11", "name": "scas_test_assessments", "img": "extracted_ppt_images/slide_27_img_2.png",
            "desc": "Stores continuous unit diagnostic evaluations, pre/post MCQ test transactions, raw scores, percentage metrics, and mastery taxonomy.",
            "pk": "id", "fk": "student_id, subject_id", "constraints": "unit_number (NOT NULL), test_type (NOT NULL), score (NOT NULL), percentage (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique test assessment attempt transaction identifier."],
                ["2", "student_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_student_profiles(id) ON DELETE CASCADE."],
                ["3", "subject_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_subjects(id) ON DELETE CASCADE."],
                ["4", "unit_number", "INT(11)", "NOT NULL", "Curriculum unit sequence number (e.g., Unit 1 through Unit 5)."],
                ["5", "unit_title", "VARCHAR(200)", "NOT NULL", "Descriptive topic / chapter heading covered by this assessment."],
                ["6", "test_type", "VARCHAR(20)", "NOT NULL", "Diagnostic evaluation classification: 'pre-test' or 'post-test'."],
                ["7", "score", "FLOAT", "NOT NULL", "Raw marks achieved in test (typically out of 25.0 points)."],
                ["8", "total_questions", "INT(11)", "DEFAULT 25", "Total questions presented in the multiple-choice assessment."],
                ["9", "percentage", "FLOAT", "NOT NULL", "Calculated performance percentage: (score / total_questions) * 100."],
                ["10", "mastery_level", "VARCHAR(50)", "DEFAULT 'Intermediate'", "Categorical taxonomy: 'Beginner', 'Intermediate', 'Mastered'."],
                ["11", "submitted_at", "DATETIME", "DEFAULT NOW", "Submission timestamp for speed, telemetry & placement leaderboard."]
            ]
        },
        {
            "num": "4.2.12", "name": "scas_fee_payments", "img": "extracted_ppt_images/slide_28_img_2.png",
            "desc": "Stores student financial fee ledgers, transaction records, clearance status, institutional receipts, and payment gateway references.",
            "pk": "id", "fk": "student_id -> scas_student_profiles(id)", "constraints": "receipt_no (UNIQUE, NULL), transaction_id (UNIQUE, NULL), status (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique fee transaction ledger identifier."],
                ["2", "student_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_student_profiles(id) ON DELETE CASCADE."],
                ["3", "amount", "FLOAT", "NOT NULL", "Transaction amount in institutional currency (e.g., 65000.00)."],
                ["4", "payment_date", "DATETIME", "DEFAULT NOW", "Timestamp when payment was confirmed or recorded in ledger."],
                ["5", "status", "VARCHAR(20)", "NOT NULL", "Fee clearance state: 'Paid', 'Pending', or 'Overdue'."],
                ["6", "receipt_no", "VARCHAR(50)", "UNIQUE, NULL", "Unique institutional receipt sequence number (e.g., 'REC-MCA24005-CSV')."],
                ["7", "transaction_id", "VARCHAR(50)", "UNIQUE, NULL", "External banking / UPI reference transaction code (e.g., 'TXN-984712-SUCCESS')."]
            ]
        },
        {
            "num": "4.2.13", "name": "scas_leave_applications", "img": "extracted_ppt_images/slide_29_img_2.png",
            "desc": "Stores institutional leave applications, leave categories, absence date spans, applicant justifications, and approval workflow states.",
            "pk": "id", "fk": "user_id -> scas_users(id)", "constraints": "user_id (NOT NULL), leave_type (NOT NULL), start_date (NOT NULL), end_date (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique leave application identifier."],
                ["2", "user_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_users(id) ON DELETE CASCADE."],
                ["3", "leave_type", "VARCHAR(50)", "NOT NULL", "Leave classification: 'Sick Leave', 'Casual Leave', 'Duty Leave'."],
                ["4", "start_date", "DATE", "NOT NULL", "Inclusive start date of proposed absence (YYYY-MM-DD)."],
                ["5", "end_date", "DATE", "NOT NULL", "Inclusive completion date of proposed absence (YYYY-MM-DD)."],
                ["6", "reason", "TEXT", "NOT NULL", "Applicant's textual justification, medical note details, or on-duty brief."],
                ["7", "status", "VARCHAR(20)", "DEFAULT 'Pending'", "Workflow approval status: 'Pending', 'Approved', 'Rejected'."],
                ["8", "applied_at", "DATETIME", "DEFAULT NOW", "Submission timestamp for review SLA tracking."]
            ]
        }
    ]

    for item in DATA_DICT_SPEC:
        add_h3(f"{item['num']} Table: `{item['name']}`")
        add_p(f"Description: {item['desc']}")
        add_bullet(f"Primary Key: {item['pk']}  |  Foreign Keys: {item['fk']}", "Key Constraints: ")
        add_bullet(item['constraints'], "Integrity Rules: ")

        if os.path.exists(item['img']):
            add_image_figure(item['img'], f"Data Dictionary Card — `{item['name']}`", width_inches=6.0)

        t_col = doc.add_table(rows=1, cols=5)
        headers_tbl = ["No.", "Field Name", "Data Type", "Constraints", "Description"]
        style_table(t_col, [0.5, 1.4, 1.1, 1.4, 1.87], headers_tbl, item['cols'])

    add_h2("4.3 Entity-Relationship (ER) Diagram")
    add_p("The Entity-Relationship (ER) Diagram visually details the relational connections between system entities. The diagram models the complete academic lifecycle from Course setup down to individual attendance event transactions and grade cards:")
    add_bullet("One Course has multiple Batches (1:N), Subjects (1:N), and enrolled Student Profiles (1:N).", "• Course Relationships: ")
    add_bullet("Each User has an optional 1:1 Profile extension (StudentProfile or FacultyProfile) determined by the `role` attribute.", "• User Polymorphism: ")
    add_bullet("Students participate in 1:N Attendance event logs, 1:N Marks entries, 1:N Semester Results, 1:N Fee Payments, and 1:N Leave Applications.", "• Student Transaction Ledgers: ")
    add_bullet("Deleting a Course or Batch cascades to clean up dependent student profiles, marks, and attendance without leaving orphaned rows.", "• Referential Cascade Integrity: ")

    er_img = "extracted_ppt_images/slide_30_img_2.png"
    if not os.path.exists(er_img):
        er_img = "scas_er_diagram.png"
    add_image_figure(er_img, "Entity-Relationship (ER) Diagram of Smart College Analytics System (scas_db)", width_inches=6.2)

    add_h2("4.4 Object-Oriented Modeling (UML Diagrams)")

    add_h3("4.4.1 Use Case Diagrams")
    add_p("Use Case diagrams model the interaction between actors (Administrator, Faculty, Student) and system business processes:")
    add_bullet("System configuration, batch account registration, CSV roster uploads, timetable scheduling, fee auditing, and leave approval.", "Administrator Actor: ")
    add_bullet("Daily session attendance marking, continuous internal evaluation (CIE), placement quiz management, and student risk monitoring.", "Faculty Actor: ")
    add_bullet("Academic performance dashboard review, SGPA/CGPA transcript downloads, simulated fee payment, and digital leave requests.", "Student Actor: ")

    uc1_img = "extracted_ppt_images/slide_31_img_2.png"
    if os.path.exists(uc1_img):
        add_image_figure(uc1_img, "Use Case Diagram — Overall System Workflow & Actor Boundaries", width_inches=5.8)

    uc2_img = "extracted_ppt_images/slide_32_img_2.png"
    if os.path.exists(uc2_img):
        add_image_figure(uc2_img, "Use Case Diagram — Detailed Subsystem & Actor Interactions", width_inches=5.8)

    add_h3("4.4.2 Sequence Diagram")
    add_p("The Sequence Diagram illustrates the step-by-step chronological message flow between User Interface components, Flask Blueprints, Controller Services, SQLAlchemy ORM, and the MySQL Database during core transactions such as User Authentication, Attendance Logging, and Fee Settlement:")

    seq_img = "extracted_ppt_images/slide_33_img_2.png"
    if not os.path.exists(seq_img):
        seq_img = "scas_sequence_diagram.png"
    add_image_figure(seq_img, "Sequence Diagram — End-to-End Transactional Execution Flow", width_inches=6.2)

    add_h3("4.4.3 Collaboration Diagram")
    add_p("The Collaboration (Communication) Diagram depicts object relationships and numbered message passing routes across runtime components during academic operations:")

    collab_img = "extracted_ppt_images/slide_34_img_2.png"
    if not os.path.exists(collab_img):
        collab_img = "scas_collaboration_diagram.png"
    add_image_figure(collab_img, "Collaboration Diagram — Object Interaction & Message Routing Paths", width_inches=6.2)

    add_h3("4.4.4 Class Diagram")
    add_p("The Class Diagram illustrates the object-oriented structure of the backend domain model, showing class attributes, methods, visibility modifiers, inheritance relationships, and multi-cardinality associations:")

    class_img = "extracted_ppt_images/slide_35_img_2.png"
    if not os.path.exists(class_img):
        class_img = "scas_class_diagram.png"
    add_image_figure(class_img, "Class Diagram — Object-Oriented Domain Entities & ORM Methods", width_inches=6.2)

    add_h3("4.4.5 Activity & System Architecture / DFD Diagrams")
    add_p("The Activity Diagram models decision branching, conditional approvals, and process flows from user login to final grade calculation:")

    if os.path.exists("scas_activity_diagram.png"):
        add_image_figure("scas_activity_diagram.png", "Activity Diagram — Operational Workflow & Decision Gateways", width_inches=6.0)

    if os.path.exists("scas_system_architecture_dfd.png"):
        add_image_figure("scas_system_architecture_dfd.png", "System Architecture & Level-1 Data Flow Diagram (DFD)", width_inches=6.0)

    add_h2("4.5 Input Design Specifications")
    add_p("The input design of SCAS focuses on ergonomics, minimum keystrokes, and multi-tier defensive validation. Each input interface is built to prevent bad data entry before it reaches persistent storage:")

    INPUT_SCREENS = [
        {
            "title": "4.5.1 Authentication & Portal Login Screen (`login.html`)",
            "img": "extracted_ppt_images/slide_36_img_2.png",
            "desc": "Single unified entry gateway for Administrators, Faculty, and Students with automatic role-based redirection to `/admin`, `/faculty`, or `/student`.",
            "fields": [
                ["username / email", "Text Box", "VARCHAR(120)", "YES", "Accepts unique username or email address."],
                ["password", "Password Box", "VARCHAR(255)", "YES", "Masked characters; verified via Scrypt hash."],
                ["remember_me", "Checkbox", "BOOLEAN", "NO", "Preserves Flask session cookie across restart."],
                ["csrf_token", "Hidden Field", "VARCHAR(64)", "YES", "Synchronizer Token Pattern CSRF prevention."]
            ]
        },
        {
            "title": "4.5.2 User Account Creation & Credential Dispatch (`admin/users.html`)",
            "img": "extracted_ppt_images/slide_37_img_2.png",
            "desc": "Administrative provisioning console for registering new students and faculty members with automatic temporary password email dispatch.",
            "fields": [
                ["name", "Text Input", "VARCHAR(100)", "YES", "Full legal institutional name of user."],
                ["username", "Text Input", "VARCHAR(80)", "YES", "System login identifier; checked for uniqueness."],
                ["email", "Email Input", "VARCHAR(120)", "YES", "Globally unique contact email address."],
                ["role", "Dropdown", "VARCHAR(20)", "YES", "Selector: 'admin', 'faculty', or 'student'."],
                ["department / roll_no", "Text Input", "VARCHAR(100/30)", "YES", "Dept for faculty; unique Roll No for student."],
                ["batch_id / course_id", "Dropdown", "INT(11)", "COND", "Mandatory foreign key mapping for student accounts."]
            ]
        },
        {
            "title": "4.5.3 Daily Class Attendance Register (`faculty/attendance.html`)",
            "img": "extracted_ppt_images/slide_38_img_2.png",
            "desc": "Faculty attendance register featuring a 'Mark All Present' quick master switch and real-time attendance percentage recalculation.",
            "fields": [
                ["subject_id", "Dropdown", "INT(11)", "YES", "Must match faculty_id in scas_subjects."],
                ["batch_id", "Dropdown", "INT(11)", "YES", "Target academic cohort receiving instruction."],
                ["date", "Date Picker", "DATE", "YES", "Lecture date (defaults to today; YYYY-MM-DD)."],
                ["status[student_id]", "Toggle Switch", "VARCHAR(10)", "YES", "Radio choice: 'Present' or 'Absent' per student."]
            ]
        },
        {
            "title": "4.5.4 Continuous Internal Evaluation (CIE) Marks Entry (`faculty/marks.html`)",
            "img": "extracted_ppt_images/slide_39_img_2.png",
            "desc": "Faculty mark evaluation grid supporting Midterm 1, Midterm 2, Assignments, and Finals with boundary validation.",
            "fields": [
                ["subject_id", "Dropdown", "INT(11)", "YES", "Assigned subject selector."],
                ["exam_type", "Dropdown", "VARCHAR(30)", "YES", "'Midterm 1', 'Midterm 2', 'Assignment', 'Final'."],
                ["max_marks", "Numeric Input", "FLOAT", "YES", "Benchmark total (30 for Midterms, 20 for Assignments)."],
                ["marks_obtained", "Numeric Grid", "FLOAT", "YES", "Enforces range: 0.0 <= marks_obtained <= max_marks."]
            ]
        },
        {
            "title": "4.5.5 Student Fee Payment Gateway (`student/payment.html`)",
            "img": "extracted_ppt_images/slide_40_img_2.png",
            "desc": "Interactive simulated banking payment gateway supporting UPI, Net Banking, and Debit Cards with idempotent receipt generation.",
            "fields": [
                ["student_id", "Read-Only / Token", "INT(11)", "YES", "Authenticated student matriculation identity."],
                ["amount", "Read-Only Currency", "FLOAT", "YES", "Outstanding semester fee balance (e.g., ₹65,000.00)."],
                ["payment_mode", "Radio / Tabs", "VARCHAR(20)", "YES", "'UPI QR', 'Credit/Debit Card', 'Net Banking'."],
                ["card_or_upi_id", "Masked Input", "VARCHAR(50)", "YES", "External banking reference handle / card details."],
                ["transaction_id", "Generated / Ext", "VARCHAR(50)", "YES", "Unique reference code (e.g., 'TXN-984712-SUCCESS')."]
            ]
        },
        {
            "title": "4.5.6 Institutional Leave Application Submission (`student/leave.html`)",
            "img": "extracted_ppt_images/slide_41_img_2.png",
            "desc": "Multi-tier leave application portal allowing students and faculty to submit leave requests with chronological date validation.",
            "fields": [
                ["user_id", "Session Binding", "INT(11)", "YES", "Authenticated applicant (scas_users.id)."],
                ["leave_type", "Dropdown", "VARCHAR(50)", "YES", "'Sick Leave', 'Casual Leave', 'Duty Leave'."],
                ["start_date", "Date Picker", "DATE", "YES", "Inclusive start date of proposed absence."],
                ["end_date", "Date Picker", "DATE", "YES", "Inclusive end date; validates start_date <= end_date."],
                ["reason", "Textarea", "TEXT", "YES", "Detailed written explanation & doctor note details."]
            ]
        }
    ]

    for scr in INPUT_SCREENS:
        add_h3(scr["title"])
        add_p(f"Functional Purpose: {scr['desc']}")
        if os.path.exists(scr["img"]):
            add_image_figure(scr["img"], f"Input Screen Mockup — {scr['title']}", width_inches=6.0)
        t_inp = doc.add_table(rows=1, cols=5)
        headers_inp = ["Field Name", "UI Control", "Data Type", "Req?", "Validation Rules & Constraints"]
        style_table(t_inp, [1.4, 1.1, 1.0, 0.6, 2.17], headers_inp, scr["fields"])

    add_h2("4.6 Output Design Specifications")
    add_p("The output design of SCAS incorporates multi-channel deliverables: interactive real-time dashboards, predictive AI risk alerts, official printable transcripts, fee payment receipts, and automated transactional emails:")

    OUTPUT_SCREENS = [
        {
            "title": "4.6.1 Executive Administrator Analytics Dashboard (`admin/dashboard.html`)",
            "img": "extracted_ppt_images/slide_42_img_2.png",
            "desc": "Real-time executive monitoring console displaying total student enrollment, active faculty count, revenue collected, pending fee balances, program distribution donut charts, and live activity stream.",
            "components": [
                ["Student KPI Tile", "Live Count Badge", "scas_student_profiles", "Total enrolled students count."],
                ["Faculty KPI Tile", "Live Count Badge", "scas_faculty_profiles", "Total active faculty educators count."],
                ["Revenue KPI Tile", "Currency Stat (₹)", "scas_fee_payments", "Total tuition fee revenue collected."],
                ["Pending Dues Tile", "Currency Stat (₹)", "scas_fee_payments", "Outstanding student fee balances."],
                ["Enrollment Donut Chart", "Chart.js Canvas", "scas_courses, batches", "Visual distribution across degree programs."],
                ["System Activity Stream", "Timestamped Feed", "scas_users, leaves, pay", "Live audit trail of institutional events."]
            ]
        },
        {
            "title": "4.6.2 Faculty Dashboard & AI Student Dropout Risk Alerts (`faculty/dashboard.html`)",
            "img": "extracted_ppt_images/slide_43_img_2.png",
            "desc": "Predictive academic decision console classifying students into High, Medium, or Low academic risk using weighted decision heuristics.",
            "components": [
                ["High Academic Risk", "Score >= 65.0", "🔴 RED BADGE", "Urgent 1-on-1 counseling & guardian warning dispatch."],
                ["Medium Academic Risk", "40.0 <= Score < 65.0", "🟡 YELLOW BADGE", "Targeted tutorial assignments & remedial lab sessions."],
                ["Low Academic Risk", "Score < 40.0", "🟢 GREEN BADGE", "Standard academic progression & honors project mentoring."]
            ]
        },
        {
            "title": "4.6.3 Student Academic Portal Dashboard (`student/dashboard.html`)",
            "img": "extracted_ppt_images/slide_44_img_2.png",
            "desc": "Personalized student overview displaying radial attendance meter (75% statutory compliance goal), cumulative GPA, today's schedule, and fee clearance status.",
            "components": [
                ["Attendance Gauge", "Radial Progress Dial", "scas_attendance", "Visual indicator tracking 75% exam eligibility."],
                ["Cumulative CGPA", "Numerical Badge (8.8/10)", "scas_results", "Live cumulative academic standing indicator."],
                ["Today's Timetable", "Class Schedule Grid", "scas_schedules", "Daily lecture times, subject codes, and room numbers."],
                ["Fee Clearance Ribbon", "Status Badge (Paid)", "scas_fee_payments", "Validates hall ticket exam eligibility release."]
            ]
        },
        {
            "title": "4.6.4 Semester Grade Statement & Official Academic Transcript (`student/results.html`)",
            "img": "extracted_ppt_images/slide_45_img_2.png",
            "desc": "Print-optimized official university scorecard featuring subject credits, marks obtained out of 100, letter grades ('O', 'A+', 'A', 'B+'), semester SGPA, cumulative CGPA, and Dean signature seal.",
            "components": [
                [">= 90.0 %", "Grade 'O'", "10.0 Points", "Outstanding Performance."],
                ["80.0 – 89.9 %", "Grade 'A+'", "9.0 Points", "Excellent Academic Mastery."],
                ["70.0 – 79.9 %", "Grade 'A'", "8.0 Points", "Very Good Academic Standing."],
                ["60.0 – 69.9 %", "Grade 'B+'", "7.0 Points", "Good / Above Average Performance."],
                ["< 50.0 %", "Grade 'F'", "0.0 Points", "Fail / Backlog (Requires Re-examination)."]
            ]
        },
        {
            "title": "4.6.5 Fee Payment Receipt Voucher & Class Attendance Defaulters Register",
            "img": "extracted_ppt_images/slide_46_img_2.png",
            "desc": "Print-ready financial voucher displaying unique receipt number, banking transaction ID, itemized fee heads (Tuition, Lab, Library, Exam), verified green paid seal, and tabular class attendance register isolating defaulters below 75%.",
            "components": [
                ["Receipt Number", "REC-MCA24005-CSV", "scas_fee_payments.receipt_no", "Institutional financial voucher sequence."],
                ["Banking Reference", "TXN-984712-SUCCESS", "scas_fee_payments.transaction_id", "External banking / UPI reconciliation key."],
                ["Total Paid", "₹ 65,000.00 INR", "scas_fee_payments.amount", "Complete semester fee clearance."],
                ["Defaulter Threshold", "Attendance < 75.0%", "scas_attendance", "Flags students debarred from semester examinations."]
            ]
        }
    ]

    for scr in OUTPUT_SCREENS:
        add_h3(scr["title"])
        add_p(f"Deliverable Purpose: {scr['desc']}")
        if os.path.exists(scr["img"]):
            add_image_figure(scr["img"], f"Output Deliverable Mockup — {scr['title']}", width_inches=6.0)
        t_out = doc.add_table(rows=1, cols=4)
        headers_out = ["Element / Tier", "Format / Criteria", "Source DB / Indicator", "Business Consequence / Description"]
        style_table(t_out, [1.5, 1.4, 1.5, 1.87], headers_out, scr["components"])

    add_callout(
        "Risk_Score = [ 0.45 × (100 - Attendance_%) ] + [ 0.55 × (100 - Midterm_% ) ]\n"
        "• 45% Attendance Factor: Reflects classroom attendance and regulatory compliance (<75% triggers penalty).\n"
        "• 55% Academic Score Factor: Measures conceptual mastery across continuous internal evaluations.\n"
        "• Early Detection: Flags students at risk of dropout or semester backlogs by week 4 of the academic term.",
        "PREDICTIVE AI DROPOUT RISK FORMULA"
    )

    doc.add_page_break()

    add_h1("5. SYSTEM TESTING & QUALITY ASSURANCE")

    add_h2("5.1 Testing Methodology & Strategy")
    add_p("To ensure absolute stability, security, and referential integrity across the SCAS application, a multi-phase testing strategy was implemented adhering to ISO/IEC 25010 software quality standards:")
    add_bullet("Testing individual Flask route functions, password hashing mechanisms, and ORM model constraints in isolation using Python's `unittest` framework.", "1. Unit Testing: ")
    add_bullet("Validating interaction between Blueprints, database transactions, email dispatchers, and template filters.", "2. Integration Testing: ")
    add_bullet("End-to-end verification of user journeys (e.g., student registration -> automated welcome email -> login -> attendance logging -> fee payment -> transcript generation).", "3. System & Functional Testing: ")
    add_bullet("Testing unauthorized access attempts to verify `@role_required` decorators strictly block students from admin/faculty routes.", "4. Security & RBAC Testing: ")
    add_bullet("Executing automated regression test suites on every codebase change using an in-memory SQLite test database.", "5. Regression Testing: ")

    add_h2("5.2 Comprehensive Test Cases & Execution Results")
    add_p("The table below documents 12 core test cases executed against the system during formal quality verification:")

    headers_tc = ["Test ID", "Test Scenario", "Input Data", "Expected Output", "Actual Result", "Status"]
    test_cases_data = [
        ["TC-01", "Unauthenticated Page Redirection", "GET `/admin/dashboard` without session", "Redirect (302) to `/auth/login`", "Redirected to `/auth/login` (302)", "PASS"],
        ["TC-02", "Dual Login via Username", "username='admin', password='admin123'", "Successful auth, redirect to `/admin/dashboard`", "Logged in, redirected to `/admin/dashboard`", "PASS"],
        ["TC-03", "Dual Login via Email", "username='admin@college.edu', password='admin123'", "Successful auth, redirect to `/admin/dashboard`", "Logged in, redirected to `/admin/dashboard`", "PASS"],
        ["TC-04", "Invalid Password Rejection", "username='admin', password='WrongPassword'", "Auth fails, flash message displayed", "Auth rejected, flash warning shown", "PASS"],
        ["TC-05", "RBAC Role Boundary Enforcement", "Student user requests `/faculty/marks`", "Access forbidden / redirected with warning", "Access blocked, redirected to student home", "PASS"],
        ["TC-06", "Admin Single User Creation", "Name, Email, Role='student', Batch='MCA'", "Insert into scas_users & student_profiles", "Atomic insert successful, profile created", "PASS"],
        ["TC-07", "Welcome Credential Email Dispatch", "New user creation trigger", "SMTP email sent with temp password", "Email logged to `sent_emails.log` / SMTP", "PASS"],
        ["TC-08", "Password Reset Token Security", "Request reset for `student@college.edu`", "1-hour signed URL generated", "Valid HMAC token issued & verified", "PASS"],
        ["TC-09", "Attendance Register Submission", "Subject='MCA-104', Date=Today, Status='Present'", "Insert records into `scas_attendance`", "Records saved, composite unique check passes", "PASS"],
        ["TC-10", "CIE Marks Mathematical Validation", "Marks obtained: 28.0 / Max: 30.0", "Valid float score recorded in `scas_marks`", "Score 28.0 saved successfully", "PASS"],
        ["TC-11", "Fee Payment Idempotency", "Pay ₹65,000 for MCA24005", "Receipt generated, status becomes 'Paid'", "Receipt `REC-MCA24005-CSV` generated", "PASS"],
        ["TC-12", "Semester SGPA Calculation", "Sub 1: 92 (O), Sub 2: 76 (A), Credits: 4 each", "SGPA = (10*4 + 8*4)/8 = 9.00", "Computed SGPA = 9.00 / 10.00 exactly", "PASS"]
    ]
    t_tc = doc.add_table(rows=1, cols=6)
    style_table(t_tc, [0.6, 1.3, 1.2, 1.2, 1.37, 0.6], headers_tc, test_cases_data)

    add_h2("5.3 Automated Diagnostic Verification Results")
    add_p("The system includes an automated test execution suite in `verify_system.py`. Running `python -m unittest verify_system.py` executes 10 comprehensive unit tests against an isolated in-memory database:")

    add_callout(
        "----------------------------------------------------------------------\n"
        "Ran 10 tests in 11.908s\n\n"
        "OK\n"
        "• test_unauthenticated_redirection ......... [PASSED]\n"
        "• test_database_records_seeded ............. [PASSED]\n"
        "• test_login_by_email_and_username ......... [PASSED]\n"
        "• test_admin_manual_user_creation_email .... [PASSED]\n"
        "• test_admin_bulk_student_creation ......... [PASSED]\n"
        "• test_admin_bulk_faculty_creation ......... [PASSED]\n"
        "• test_password_reset_flow ................. [PASSED]\n"
        "• test_faculty_attendance_marking .......... [PASSED]\n"
        "• test_faculty_marks_entry ................. [PASSED]\n"
        "• test_student_result_calculation_and_sgpa . [PASSED]\n\n"
        "Verification Status: 100% Core System Workflows Fully Operational.",
        "AUTOMATED TEST SUITE EXECUTION OUTPUT"
    )

    doc.add_page_break()

    add_h1("6. CONCLUSION & FUTURE ENHANCEMENTS")

    add_h2("6.1 Project Conclusion & Achievements")
    add_p("The Smart College Analytics System (SCAS) has been successfully architected, developed, and validated as an enterprise-grade academic management and predictive analytics portal for higher education institutions. The project achieved all defined functional and architectural objectives:")
    add_bullet("Replaced manual paper registers and isolated spreadsheets with a centralized, ACID-compliant MySQL database (`scas_db`).", "1. Complete Paperless Automation: ")
    add_bullet("Eliminated manual calculation mistakes in internal assessment percentages and semester grade points through automated SGPA/CGPA compilation.", "2. Error-Free Grading: ")
    add_bullet("Instituted the 45% attendance + 55% academic scores decision model to flag at-risk students weeks before final examinations.", "3. Proactive Dropout Prevention: ")
    add_bullet("Delivered transparent digital leave workflows, simulated online fee payments with instant vouchers, and automated credential dispatch via SMTP.", "4. Administrative Transparency: ")
    add_bullet("Enforced strict security protocols including Role-Based Access Control, Scrypt cryptographic hashing, and CSRF token defenses.", "5. Robust Enterprise Security: ")

    add_h2("6.2 Future Enhancements & Technological Roadmap")
    add_p("To further expand the institutional footprint of SCAS, the following technological extensions are proposed for future development iterations:")
    add_bullet("Developing native Android and iOS mobile applications using React Native or Flutter to provide real-time push notifications for timetable changes, attendance drops, and fee notices.", "1. Native Mobile Applications: ")
    add_bullet("Replacing manual class register toggles with facial recognition cameras or RFID smart-card readers installed at lecture hall entry points for automatic contactless logging.", "2. Contactless Biometric & RFID Attendance: ")
    add_bullet("Integrating Large Language Models (LLMs) to analyze student test trends and provide personalized learning roadmaps and career job recommendations based on skill proficiencies.", "3. AI Career & Curriculum Recommendation Engine: ")
    add_bullet("Issuing tamper-proof academic transcripts and semester certificates anchored to a decentralized blockchain ledger for instant university employer verification.", "4. Blockchain-Verified Degree Credentials: ")
    add_bullet("Transitioning the database architecture to support multi-campus tenant isolation, allowing university systems with multiple constituent colleges to operate within a single cloud cluster.", "5. Multi-Campus SaaS Architecture: ")

    doc.add_page_break()

    add_h1("7. BIBLIOGRAPHY & REFERENCES")

    add_h2("7.1 Textbooks & Academic Literature")
    add_bullet("Pressman, Roger S., and Bruce R. Maxim. Software Engineering: A Practitioner's Approach. 9th ed., McGraw-Hill Education, 2020.", "1. Software Engineering: ")
    add_bullet("Silberschatz, Abraham, Henry F. Korth, and S. Sudarshan. Database System Concepts. 7th ed., McGraw-Hill, 2019.", "2. Database Design: ")
    add_bullet("Grinberg, Miguel. Flask Web Development: Developing Web Applications with Python. 2nd ed., O'Reilly Media, 2018.", "3. Flask Architecture: ")
    add_bullet("Banks, Alex, and Eve Porcello. Learning React: Modern Patterns for Developing React Apps. 2nd ed., O'Reilly Media, 2020.", "4. Front-End Development: ")

    add_h2("7.2 Official Framework & Library Documentation")
    add_bullet("Flask Documentation (Version 3.0.x). Pallets Projects, https://flask.palletsprojects.com/.", "1. Flask Web Framework: ")
    add_bullet("SQLAlchemy 2.0 Documentation. SQLAlchemy Authors, https://docs.sqlalchemy.org/.", "2. SQLAlchemy ORM: ")
    add_bullet("React Official Documentation. Meta Platforms Inc., https://react.dev/.", "3. React Framework: ")
    add_bullet("Tailwind CSS Documentation. Tailwind Labs Inc., https://tailwindcss.com/docs.", "4. Tailwind CSS: ")
    add_bullet("Chart.js Open Source Documentation. Chart.js Community, https://www.chartjs.org/docs/.", "5. Chart.js Visualizations: ")
    add_bullet("PyMySQL Driver Documentation. PyMySQL Community, https://pymysql.readthedocs.io/.", "6. PyMySQL Database Connector: ")

    add_h2("7.3 Institutional Portals & Technical Articles")
    add_bullet("Ganpat University — Department of Computer Science & Applications, A. M. Patel Institute of Computer Studies (AMPICS), https://www.ganpatuniversity.ac.in/.", "1. Academic Institution: ")
    add_bullet("OWASP Foundation. \"Cross-Site Request Forgery (CSRF) & Password Storage Cheat Sheet.\" OWASP, https://cheatsheetseries.owasp.org/.", "2. Web Security Standards: ")
    add_bullet("Mozilla Developer Network (MDN). \"HTTP, Web Security, and Web APIs.\" Mozilla Corporation, https://developer.mozilla.org/.", "3. Web Standards: ")

    output_filename1 = "d:\\SCAS-HG-OR\\scas-final\\SCAS_Project_Documentation_Final.docx"
    output_filename2 = "d:\\SCAS-HG-OR\\SCAS_Project_Documentation_Final.docx"
    output_filename3 = "d:\\SCAS-HG-OR\\scas-final\\SCAS_Project_Documentation.docx"

    doc.save(output_filename1)
    doc.save(output_filename2)
    doc.save(output_filename3)

    print(f"[SUCCESS] Academic Documentation Word Document created successfully:")
    print(f" -> {output_filename1}")
    print(f" -> {output_filename2}")
    print(f" -> {output_filename3}")

if __name__ == '__main__':
    build_academic_documentation()

