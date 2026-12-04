
import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def generate_scas_university_doc():
    doc = docx.Document()

    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.9)
    section.bottom_margin = Inches(0.9)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)
    section.different_first_page_header_footer = False

    NAVY_PRIMARY = RGBColor(26, 54, 93)
    BLUE_ACCENT = RGBColor(37, 99, 235)
    DARK_TEXT = RGBColor(30, 41, 59)
    MUTED_TEXT = RGBColor(100, 116, 139)
    MAROON_ACCENT = RGBColor(153, 27, 27)
    GREEN_ACCENT = RGBColor(22, 101, 52)
    BORDER_COLOR = "CBD5E1"

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = DARK_TEXT

    header = section.header
    p_hdr1 = header.paragraphs[0]
    p_hdr1.text = ""
    p_hdr1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_hdr1.paragraph_format.space_before = Pt(0)
    p_hdr1.paragraph_format.space_after = Pt(2)
    p_hdr1.paragraph_format.tab_stops.add_tab_stop(Inches(6.27), WD_TAB_ALIGNMENT.RIGHT)

    r_hdr_inst = p_hdr1.add_run("Acharya Motibhai Patel Institute of Computer Studies")
    r_hdr_inst.font.name = 'Times New Roman'
    r_hdr_inst.font.size = Pt(10)
    r_hdr_inst.font.bold = True
    r_hdr_inst.font.color.rgb = NAVY_PRIMARY

    p_hdr2 = header.add_paragraph()
    p_hdr2.paragraph_format.space_before = Pt(0)
    p_hdr2.paragraph_format.space_after = Pt(6)
    p_hdr2.paragraph_format.tab_stops.add_tab_stop(Inches(6.27), WD_TAB_ALIGNMENT.RIGHT)

    r_hdr_title = p_hdr2.add_run("Group No - Smart College Analytics System\tPage | ")
    r_hdr_title.font.name = 'Times New Roman'
    r_hdr_title.font.size = Pt(9.5)
    r_hdr_title.font.color.rgb = MUTED_TEXT

    fld_page = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    p_hdr2._p.append(fld_page)

    pBdr = parse_xml(r'''
        <w:pBdr %s>
            <w:bottom w:val="single" w:sz="6" w:space="1" w:color="1A365D"/>
        </w:pBdr>
    ''' % nsdecls('w'))
    p_hdr2._p.get_or_add_pPr().append(pBdr)

    footer = section.footer
    p_ftr = footer.paragraphs[0]
    p_ftr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ftr.paragraph_format.space_before = Pt(6)
    r_ftr = p_ftr.add_run("MCA Sem-3 [2025-2027]  |  Ganpat University, Ganpat Vidyanagar - 384012")
    r_ftr.font.name = 'Times New Roman'
    r_ftr.font.size = Pt(8.5)
    r_ftr.font.color.rgb = MUTED_TEXT

    def add_chapter_heading(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(12)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = NAVY_PRIMARY
        return p

    def add_sec_heading(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = NAVY_PRIMARY
        return p

    def add_subsec_heading(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = BLUE_ACCENT
        return p

    def add_subsubsec_heading(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = DARK_TEXT
        return p

    def add_p(text, bold_prefix="", italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_b = p.add_run(bold_prefix)
            r_b.font.name = 'Times New Roman'
            r_b.font.size = Pt(11)
            r_b.font.bold = True
            r_b.font.color.rgb = DARK_TEXT
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)
        r_t.font.italic = italic
        r_t.font.color.rgb = DARK_TEXT
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_b = p.add_run(bold_prefix)
            r_b.font.name = 'Times New Roman'
            r_b.font.size = Pt(11)
            r_b.font.bold = True
            r_b.font.color.rgb = NAVY_PRIMARY
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)
        r_t.font.color.rgb = DARK_TEXT
        return p

    def add_callout(text, title="NOTE"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.27)

        shd = parse_xml(r'<w:shd %s w:fill="F1F5F9"/>' % nsdecls('w'))
        cell._tc.get_or_add_tcPr().append(shd)

        borders = parse_xml(r'''
            <w:tcBorders %s>
                <w:top w:val="none"/>
                <w:left w:val="single" w:sz="36" w:space="0" w:color="1A365D"/>
                <w:bottom w:val="none"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        ''' % nsdecls('w'))
        cell._tc.get_or_add_tcPr().append(borders)

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.left_indent = Inches(0.15)
        p.paragraph_format.right_indent = Inches(0.15)

        r_t = p.add_run(f"■ {title}: ")
        r_t.bold = True
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(10.5)
        r_t.font.color.rgb = NAVY_PRIMARY

        r_b = p.add_run(text)
        r_b.font.name = 'Times New Roman'
        r_b.font.size = Pt(10)
        r_b.font.color.rgb = DARK_TEXT

        sp = doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(4)

    def style_table(table, col_widths, headers, data, font_size=Pt(9.5)):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        hdr_cells = table.rows[0].cells
        for i, header_text in enumerate(headers):
            hdr_cells[i].text = header_text
            hdr_cells[i].width = Inches(col_widths[i])
            shd = parse_xml(r'<w:shd %s w:fill="1A365D"/>' % nsdecls('w'))
            hdr_cells[i]._tc.get_or_add_tcPr().append(shd)
            p = hdr_cells[i].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.size = Pt(10)

        for row_idx, row_data in enumerate(data):
            row_cells = table.add_row().cells
            bg_color = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
            for col_idx, cell_value in enumerate(row_data):
                row_cells[col_idx].text = str(cell_value)
                row_cells[col_idx].width = Inches(col_widths[col_idx])
                shd = parse_xml(r'<w:shd %s w:fill="%s"/>' % (nsdecls('w'), bg_color))
                row_cells[col_idx]._tc.get_or_add_tcPr().append(shd)
                p = row_cells[col_idx].paragraphs[0]
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after = Pt(3)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = font_size
                    run.font.color.rgb = DARK_TEXT

        tblPr = table._tbl.tblPr
        borders = parse_xml(r'''
            <w:tblBorders %s>
                <w:top w:val="single" w:sz="6" w:space="0" w:color="1A365D"/>
                <w:bottom w:val="single" w:sz="8" w:space="0" w:color="1A365D"/>
                <w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
                <w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>
                <w:insideV w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>
            </w:tblBorders>
        ''' % nsdecls('w'))
        tblPr.append(borders)

        sp = doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(4)

    def add_image_figure(image_path, caption, width_inches=6.0):
        candidates = [
            image_path,
            os.path.join("d:\\SCAS-HG-OR\\scas-final", image_path),
            os.path.join("d:\\SCAS-HG-OR", image_path),
            os.path.join("d:\\SCAS-HG-OR\\extracted_ppt_images", os.path.basename(image_path))
        ]
        chosen_path = None
        for cand in candidates:
            if os.path.exists(cand):
                chosen_path = cand
                break

        if chosen_path:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(4)
            run = p.add_run()
            run.add_picture(chosen_path, width=Inches(width_inches))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(10)
            r_c = p_cap.add_run(f"Figure: {caption}")
            r_c.font.name = 'Times New Roman'
            r_c.font.size = Pt(9.5)
            r_c.font.italic = True
            r_c.font.bold = True
            r_c.font.color.rgb = MUTED_TEXT
        else:
            add_callout(f"Image resource '{image_path}' not found on local disk.", "RESOURCE NOTE")

    logo_path = "D:\\SCAS-HG-OR\\extracted_ppt_images\\slide_1_img_3.png"
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(12)
        p_logo.paragraph_format.space_after = Pt(14)
        r_l = p_logo.add_run()
        r_l.add_picture(logo_path, width=Inches(3.2))

    p_a = doc.add_paragraph()
    p_a.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_a.paragraph_format.space_before = Pt(8)
    p_a.paragraph_format.space_after = Pt(2)
    r_a = p_a.add_run("A\nProject Report\nOn")
    r_a.font.name = 'Times New Roman'
    r_a.font.size = Pt(14)
    r_a.font.bold = True
    r_a.font.color.rgb = DARK_TEXT

    p_t = doc.add_paragraph()
    p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t.paragraph_format.space_before = Pt(10)
    p_t.paragraph_format.space_after = Pt(14)
    r_t = p_t.add_run("Smart College Analytics System\n(SCAS)")
    r_t.font.name = 'Times New Roman'
    r_t.font.size = Pt(22)
    r_t.font.bold = True
    r_t.font.color.rgb = NAVY_PRIMARY

    p_subm = doc.add_paragraph()
    p_subm.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_subm.paragraph_format.space_before = Pt(6)
    p_subm.paragraph_format.space_after = Pt(14)
    p_subm.paragraph_format.line_spacing = 1.2
    r_subm = p_subm.add_run(
        "Project report submitted to Ganpat University in the partial fulfillment of the\n"
        "requirement for the award of the Degree of Master of Computer Applications."
    )
    r_subm.font.name = 'Times New Roman'
    r_subm.font.size = Pt(11)
    r_subm.font.italic = True
    r_subm.font.color.rgb = DARK_TEXT

    p_batch = doc.add_paragraph()
    p_batch.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_batch.paragraph_format.space_after = Pt(14)
    r_batch = p_batch.add_run("MCA Sem-3 [2025-2027]")
    r_batch.font.name = 'Times New Roman'
    r_batch.font.size = Pt(13)
    r_batch.font.bold = True
    r_batch.font.color.rgb = MAROON_ACCENT

    p_cand = doc.add_paragraph()
    p_cand.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cand.paragraph_format.space_before = Pt(6)
    p_cand.paragraph_format.space_after = Pt(16)
    p_cand.paragraph_format.line_spacing = 1.2
    
    r_c1 = p_cand.add_run("25034211015\nGoswami Himanshu S.\n\nand\n\n25034211073\nSathavara Jignesh S.")
    r_c1.font.name = 'Times New Roman'
    r_c1.font.size = Pt(12)
    r_c1.font.bold = True
    r_c1.font.color.rgb = DARK_TEXT

    p_g = doc.add_paragraph()
    p_g.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_g.paragraph_format.space_before = Pt(10)
    p_g.paragraph_format.space_after = Pt(6)
    p_g.paragraph_format.line_spacing = 1.2

    rg_head = p_g.add_run("Under the Guidance of\n")
    rg_head.font.name = 'Times New Roman'
    rg_head.font.size = Pt(11)
    rg_head.font.bold = True

    rg_name = p_g.add_run("Prof. C. D. Patel\n")
    rg_name.font.name = 'Times New Roman'
    rg_name.font.size = Pt(12)
    rg_name.font.bold = True
    rg_name.font.color.rgb = NAVY_PRIMARY

    rg_inst = p_g.add_run(
        "Acharya Motibhai Patel Institute of Computer Studies,\n"
        "Ganpat University, Ganpat Vidyanagar - 384012.\n"
        "November-2026"
    )
    rg_inst.font.name = 'Times New Roman'
    rg_inst.font.size = Pt(11)
    rg_inst.font.bold = True
    rg_inst.font.color.rgb = DARK_TEXT

    doc.add_page_break()

    p_plg_t = doc.add_paragraph()
    p_plg_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_plg_t.paragraph_format.space_before = Pt(6)
    p_plg_t.paragraph_format.space_after = Pt(4)
    r = p_plg_t.add_run("PLAGIARISM DECLARATION FORM")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = NAVY_PRIMARY

    p_inst_plg = doc.add_paragraph()
    p_inst_plg.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst_plg.paragraph_format.space_after = Pt(10)
    r_sub_plg = p_inst_plg.add_run(
        "This form must be completed, signed and attached to all assignments/ projects / dissertations.\n"
        "Please complete the information below (using BLOCK LETTERS):"
    )
    r_sub_plg.font.name = 'Times New Roman'
    r_sub_plg.font.size = Pt(10)
    r_sub_plg.font.italic = True

    tbl_plg_meta = doc.add_table(rows=3, cols=2)
    tbl_plg_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_plg_meta.cell(0, 0).width = Inches(3.13)
    tbl_plg_meta.cell(0, 1).width = Inches(3.14)
    tbl_plg_meta.cell(1, 0).width = Inches(3.13)
    tbl_plg_meta.cell(1, 1).width = Inches(3.14)
    tbl_plg_meta.cell(2, 0).width = Inches(6.27)

    c00 = tbl_plg_meta.cell(0, 0).paragraphs[0]
    c00.paragraph_format.space_before = Pt(3)
    c00.paragraph_format.space_after = Pt(3)
    r = c00.add_run("Student’s Name: ")
    r.bold = True
    c00.add_run("GOSWAMI HIMANSHU S. & SATHAVARA JIGNESH S.")

    c01 = tbl_plg_meta.cell(0, 1).paragraphs[0]
    c01.paragraph_format.space_before = Pt(3)
    c01.paragraph_format.space_after = Pt(3)
    r = c01.add_run("Enrollment No.: ")
    r.bold = True
    c01.add_run("25034211015 / 25034211073")

    c10 = tbl_plg_meta.cell(1, 0).paragraphs[0]
    c10.paragraph_format.space_before = Pt(3)
    c10.paragraph_format.space_after = Pt(3)
    r = c10.add_run("Batch Code: ")
    r.bold = True
    c10.add_run("MCA 2025-2027")

    c11 = tbl_plg_meta.cell(1, 1).paragraphs[0]
    c11.paragraph_format.space_before = Pt(3)
    c11.paragraph_format.space_after = Pt(3)
    r = c11.add_run("Academic Term: ")
    r.bold = True
    c11.add_run("Semester III (2025-26)")

    c20 = tbl_plg_meta.cell(2, 0).paragraphs[0]
    c20.paragraph_format.space_before = Pt(3)
    c20.paragraph_format.space_after = Pt(3)
    r = c20.add_run("Subject Name: ")
    r.bold = True
    c20.add_run("M.C.A. SEM – III P13A6SDP1 System Development Project - I")

    tblPr = tbl_plg_meta._tbl.tblPr
    borders = parse_xml(r'''
        <w:tblBorders %s>
            <w:top w:val="single" w:sz="6" w:space="0" w:color="1A365D"/>
            <w:bottom w:val="single" w:sz="6" w:space="0" w:color="1A365D"/>
            <w:left w:val="single" w:sz="6" w:space="0" w:color="1A365D"/>
            <w:right w:val="single" w:sz="6" w:space="0" w:color="1A365D"/>
            <w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
            <w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>
        </w:tblBorders>
    ''' % nsdecls('w'))
    tblPr.append(borders)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    p_mla = doc.add_paragraph()
    p_mla.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_mla.paragraph_format.space_after = Pt(8)
    p_mla.paragraph_format.line_spacing = 1.15
    r_mla = p_mla.add_run(
        "The following definition of plagiarism is taken from the MLA Handbook for Writers of Research Papers, "
        "Theses and Dissertations (MLA: New York, 1977, 99 4-5) “Plagiarism may take the form of repeating "
        "another’s sentences as your own, adopting a particularly apt phrase as your own, paraphrasing someone "
        "else’s argument as your own, or even presenting someone else’s line of thinking in the development of a "
        "thesis as though it were your own. In short, to plagiarize is to give the impression that you have written or "
        "thought something that you have in fact borrowed from another. Although a writer may use other "
        "person’s words and thoughts they must be acknowledged as such (by the use of the appropriate reference, "
        "and by the insertion of quotation marks around any words directly quoted.”"
    )
    r_mla.font.name = 'Times New Roman'
    r_mla.font.size = Pt(9.5)
    r_mla.font.italic = True
    r_mla.font.color.rgb = DARK_TEXT

    p_pd = doc.add_paragraph()
    p_pd.paragraph_format.space_before = Pt(6)
    p_pd.paragraph_format.space_after = Pt(4)
    r = p_pd.add_run("PLAGIARISM DECLARATION")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = NAVY_PRIMARY

    add_bullet("I acknowledge and understand that plagiarism is wrong and that it constitutes academic theft.", "1. ")
    add_bullet("I understand that my written work must be accurately referenced. I have followed the rules and conventions concerning referencing laid out in the course outline for this course.", "2. ")
    add_bullet("I have not allowed, nor will I in the future allow, anyone to copy my work with the intentions of passing it off as his or her work. I also accept that submitting identical work to someone else (a syndicate assignment) constitutes a form of plagiarism. I accept that the same principle applies to authorized group work.", "3. ")

    p_pw = doc.add_paragraph()
    p_pw.paragraph_format.space_before = Pt(6)
    p_pw.paragraph_format.space_after = Pt(4)
    r = p_pw.add_run("PLAGIARISM WARNING")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = MAROON_ACCENT

    add_bullet("Any student found to have committed or aided and abetted the offence of plagiarism may be subjected to the following penalties depending on the severity of his involvement in the offence.", "1. ")
    p_sub1 = doc.add_paragraph()
    p_sub1.paragraph_format.left_indent = Inches(0.4)
    p_sub1.paragraph_format.space_after = Pt(2)
    p_sub1.add_run("i. The student shall receive no marks or a reduction of marks for the relevant academic assignment, project or dissertation;")
    p_sub2 = doc.add_paragraph()
    p_sub2.paragraph_format.left_indent = Inches(0.4)
    p_sub2.paragraph_format.space_after = Pt(4)
    p_sub2.add_run("ii. Subsequent offences will attract more severe penalties, including possible termination of studies.")
    add_bullet("Students should seek clarification from their respective lecturers, tutors or supervisors if they are unsure whether they are plagiarizing the work of another person.", "2. ")

    p_dbs = doc.add_paragraph()
    p_dbs.paragraph_format.space_before = Pt(6)
    p_dbs.paragraph_format.space_after = Pt(4)
    r = p_dbs.add_run("DECLARATION BY STUDENT")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = NAVY_PRIMARY

    add_p("I have read and understood the above definition of plagiarism. I am aware of and understand the Institute’s policy on plagiarism. I declare that all material in this assignment/project/dissertation is my own work and does not involve plagiarism.")

    tbl_sig_plg = doc.add_table(rows=1, cols=2)
    tbl_sig_plg.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_sig_plg.cell(0, 0).width = Inches(3.13)
    tbl_sig_plg.cell(0, 1).width = Inches(3.14)

    p_sig1 = tbl_sig_plg.cell(0, 0).paragraphs[0]
    p_sig1.paragraph_format.space_before = Pt(20)
    p_sig1.add_run("Student’s Signature:\n\n1. _______________________\n   (Goswami Himanshu S.)\n\n2. _______________________\n   (Sathavara Jignesh S.)").font.bold = True

    p_sig2 = tbl_sig_plg.cell(0, 1).paragraphs[0]
    p_sig2.paragraph_format.space_before = Pt(20)
    p_sig2.add_run("Date: 02 / 11 / 2026\n\nPlace: Ganpat Vidyanagar\nMehsana, Gujarat").font.bold = True

    doc.add_page_break()

    p_cert_date = doc.add_paragraph()
    p_cert_date.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_cert_date.paragraph_format.space_before = Pt(4)
    p_cert_date.paragraph_format.space_after = Pt(10)
    r_cd = p_cert_date.add_run("Date: 02 / 11 / 2026")
    r_cd.font.name = 'Times New Roman'
    r_cd.font.size = Pt(11)
    r_cd.font.bold = True

    p_cert_title = doc.add_paragraph()
    p_cert_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert_title.paragraph_format.space_before = Pt(4)
    p_cert_title.paragraph_format.space_after = Pt(2)
    r_ct = p_cert_title.add_run("CERTIFICATE")
    r_ct.font.name = 'Times New Roman'
    r_ct.font.size = Pt(18)
    r_ct.font.bold = True
    r_ct.font.color.rgb = NAVY_PRIMARY

    p_whom = doc.add_paragraph()
    p_whom.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_whom.paragraph_format.space_after = Pt(16)
    r_w = p_whom.add_run("TO WHOM SO EVER IT MAY CONCERN")
    r_w.font.name = 'Times New Roman'
    r_w.font.size = Pt(13)
    r_w.font.bold = True
    r_w.font.color.rgb = MAROON_ACCENT

    p_cert_body = doc.add_paragraph()
    p_cert_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_cert_body.paragraph_format.line_spacing = 1.25
    p_cert_body.paragraph_format.space_after = Pt(16)
    r_cb = p_cert_body.add_run(
        "This is to certify that the following students of M.C.A. Semester-III "
        "(P13A6SDP1 System Development Project - I) have completed their project work titled "
        "\"Smart College Analytics System (SCAS)\" satisfactorily fulfill the requirement of "
        "M.C.A Semester-III, Ganpat University, Ganpat Vidyanagar, in the Year 2025-26."
    )
    r_cb.font.name = 'Times New Roman'
    r_cb.font.size = Pt(12)
    r_cb.font.color.rgb = DARK_TEXT

    tbl_cert_st = doc.add_table(rows=1, cols=3)
    headers_st = ["Enrollment No", "Name", "Exam No"]
    st_data = [
        ["25034211015", "Goswami Himanshu S.", "MCA3-25-015"],
        ["25034211073", "Sathavara Jignesh S.", "MCA3-25-073"]
    ]
    style_table(tbl_cert_st, [2.0, 2.77, 1.5], headers_st, st_data, font_size=Pt(10.5))

    doc.add_paragraph().paragraph_format.space_after = Pt(36)

    tbl_cert_sig = doc.add_table(rows=1, cols=3)
    tbl_cert_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_cert_sig.cell(0, 0).width = Inches(2.1)
    tbl_cert_sig.cell(0, 1).width = Inches(2.1)
    tbl_cert_sig.cell(0, 2).width = Inches(2.07)

    p1 = tbl_cert_sig.cell(0, 0).paragraphs[0]
    p1.paragraph_format.space_before = Pt(36)
    p1.add_run("_____________________\nExternal/Internal Guide\n(Prof. C. D. Patel)").font.bold = True

    p2 = tbl_cert_sig.cell(0, 1).paragraphs[0]
    p2.paragraph_format.space_before = Pt(36)
    p2.add_run("_____________________\nProject Co-ordinator\n(Dr. Nirbhay Chaubey)").font.bold = True

    p3 = tbl_cert_sig.cell(0, 2).paragraphs[0]
    p3.paragraph_format.space_before = Pt(36)
    p3.add_run("_____________________\nPrincipal\n(Prof. C. D. Patel)").font.bold = True

    doc.add_page_break()

    add_chapter_heading("PREFACE")
    add_p(
        "In the contemporary landscape of tertiary education, academic institutions are navigating an imperative transition from decentralized, manual administrative record-keeping to unified, data-driven academic intelligence systems. The Master of Computer Applications (MCA) curriculum at Acharya Motibhai Patel Institute of Computer Studies (AMPICS), Ganpat University, emphasizes bridging rigorous theoretical software engineering principles with high-impact, enterprise-ready real-world software solutions. As an integral component of the Semester III curriculum, the course P13A6SDP1 System Development Project - I provides a rigorous platform for students to conceptualize, design, architect, implement, and validate robust information systems."
    )
    add_p(
        "The project entitled \"Smart College Analytics System (SCAS)\" addresses the operational vulnerabilities, data fragmentation, calculation latencies, and communication bottlenecks endemic to traditional college administration. Conventional paradigms relying on paper attendance registers, isolated spreadsheet tabulation, physical notice boards, and offline fee payment queues impose immense clerical overhead on academic educators and leave administrative leaders devoid of timely, proactive insights into student academic performance."
    )
    add_p(
        "SCAS is engineered as a responsive, multi-tenant academic ERP and predictive analytics web application. By harmonizing Python 3.12+ and Flask WSGI backend services with modern responsive front-end interfaces, an ACID-compliant MySQL relational database, and predictive academic decision heuristics, the platform synthesizes attendance tracking, continuous internal evaluations (CIE), automated SGPA/CGPA compilation, fee reconciliation, diagnostic pre-test/post-test assessments, and career placement aptitude telemetry into an integrated institutional hub."
    )
    add_p(
        "This project documentation serves as an exhaustive technical specification of the system development lifecycle. It encapsulates thorough domain analysis, requirements elicitation, relational schema normalization across 13 core entities, unified modeling language (UML) structural and behavioral specifications, multi-tier input/output designs, rigorous validation testing suites, and a forward-looking technological roadmap. It is our earnest aspiration that SCAS stands as a viable, scalable technological blueprint for institutional digital transformation."
    )

    doc.add_page_break()

    add_chapter_heading("ACKNOWLEDGEMENT")
    add_p(
        "The successful completion of any substantial software development endeavor is never the outcome of isolated effort, but rather the culmination of guidance, institutional backing, intellectual mentorship, and collaborative encouragement. We take immense privilege in expressing our profound gratitude to all individuals who contributed to the realization of the Smart College Analytics System (SCAS)."
    )
    add_p(
        "First and foremost, we express our deep sense of respect, reverence, and heartfelt gratitude to our esteemed Project Guide, Prof. C. D. Patel (Associate Professor & Principal, Acharya Motibhai Patel Institute of Computer Studies, Ganpat University), for his erudite guidance, continuous technical motivation, insightful critiques, and constructive supervision throughout every phase of the project lifecycle. His keen eye for architectural robustness and practical implementation standards was instrumental in steering this project from conceptualization to operational success."
    )
    add_p(
        "We express our sincere thanks and deep gratitude to Dr. Nirbhay Chaubey (Project Co-ordinator, AMPICS, Ganpat University) for providing academic leadership, facilitating modern laboratory computing infrastructure, and establishing rigorous project milestones that kept our development schedule disciplined and focused."
    )
    add_p(
        "We are also profoundly indebted to all the faculty members, laboratory technical assistants, and administrative staff of the Department of Computer Science & Applications, AMPICS, Ganpat University, for their continuous support, user feedback, and cooperation during functional requirements gathering and testing phases."
    )
    add_p(
        "Our sincere appreciation extends to our fellow MCA colleagues and peers for their constructive suggestions, healthy technical discourse, and camaraderie during extensive software debugging sessions."
    )
    add_p(
        "Finally, words fail to adequately express our heartfelt gratitude to our beloved parents and families, whose unconditional love, patience, moral support, and boundless sacrifices have been our perpetual source of inspiration throughout our academic and software engineering pursuits."
    )

    tbl_ack_sig = doc.add_table(rows=1, cols=2)
    tbl_ack_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_ack_sig.cell(0, 0).width = Inches(3.13)
    tbl_ack_sig.cell(0, 1).width = Inches(3.14)

    pack1 = tbl_ack_sig.cell(0, 0).paragraphs[0]
    pack1.paragraph_format.space_before = Pt(24)
    pack1.add_run("Goswami Himanshu S.\nEnrollment No: 25034211015").font.bold = True

    pack2 = tbl_ack_sig.cell(0, 1).paragraphs[0]
    pack2.paragraph_format.space_before = Pt(24)
    pack2.add_run("Sathavara Jignesh S.\nEnrollment No: 25034211073").font.bold = True

    doc.add_page_break()

    add_chapter_heading("CONTENTS")
    
    headers_toc = ["No.", "Name of Content", "Page No."]
    toc_data = [
        ["1", "INTRODUCTION", "8"],
        ["", "1.1 Project Profile", "8"],
        ["", "1.2 About the Organization", "8"],
        ["2", "SYSTEM STUDY AND ANALYSIS", "9"],
        ["", "2.1 Problem Statement", "9"],
        ["", "2.2 Existing System Drawbacks", "9"],
        ["", "2.3 Proposed System", "9"],
        ["", "    2.3.1 Advantages / Comparison Study", "9"],
        ["", "    2.3.2 Modules (with short description)", "10"],
        ["3", "DEVELOPMENT ENVIRONMENTS", "12"],
        ["", "3.1 Hardware Requirement", "12"],
        ["", "3.2 Software Requirement", "12"],
        ["", "3.3 Programming Environment", "13"],
        ["", "    3.3.1 About Front-End", "13"],
        ["", "    3.3.2 About Back-End", "14"],
        ["4", "SYSTEM DESIGN AND DEVELOPMENT", "15"],
        ["", "4.1 Time line chart (Gantt chart)", "15"],
        ["", "4.2 Data Dictionary", "16"],
        ["", "4.3 E-R Diagram", "24"],
        ["", "4.4 User Modeling Language Diagrams", "26"],
        ["", "    4.4.1 Use Case Diagrams", "26"],
        ["", "    4.4.2 Activity Diagrams", "28"],
        ["", "    4.4.3 Sequence Diagrams", "29"],
        ["", "    4.4.4 Collaboration Diagrams", "30"],
        ["", "    4.4.5 Class Diagrams", "31"],
        ["", "4.5 Input Design", "32"],
        ["", "4.6 Output Design", "37"],
        ["5", "SYSTEM TESTING", "42"],
        ["", "5.1 System Testing", "42"],
        ["", "    5.1.1 Output Testing", "42"],
        ["", "    5.1.2 Validation and Verification Testing", "43"],
        ["6", "CONCLUSION AND FUTURE ENHANCEMENT", "46"],
        ["", "6.1 Conclusion", "46"],
        ["", "6.2 Future Enhancements", "46"],
        ["7", "BIBLIOGRAPHY & REFERENCES", "48"],
        ["", "7.1 Books References", "48"],
        ["", "7.2 Web References", "48"]
    ]
    tbl_toc = doc.add_table(rows=1, cols=3)
    style_table(tbl_toc, [0.6, 4.87, 0.8], headers_toc, toc_data, font_size=Pt(10))

    doc.add_page_break()

    add_chapter_heading("Chapter - 1 INTRODUCTION")

    add_sec_heading("1.1 Project Profile")
    add_p(
        "The Smart College Analytics System (SCAS) is an enterprise-grade academic management, continuous performance tracking, and predictive institutional intelligence portal designed specifically for modern higher education colleges and universities. It centralizes administrative governance, student lifecycle management, faculty teaching workflows, continuous internal assessments, and career readiness telemetry into a unified, secure web application."
    )

    headers_pp = ["Project Attribute", "Operational Specification"]
    pp_data = [
        ["Project Title", "Smart College Analytics System (SCAS)"],
        ["Academic Degree", "Master of Computer Applications (MCA) – Semester III"],
        ["Subject Code & Title", "P13A6SDP1 System Development Project - I"],
        ["Host Academic Institution", "Acharya Motibhai Patel Institute of Computer Studies (AMPICS)"],
        ["Affiliated University", "Ganpat University, Ganpat Vidyanagar, Mehsana, Gujarat – 384012"],
        ["Project Candidates", "Goswami Himanshu S. (25034211015) & Sathavara Jignesh S. (25034211073)"],
        ["Project Guide", "Prof. C. D. Patel (Associate Professor, AMPICS)"],
        ["Project Co-ordinator", "Dr. Nirbhay Chaubey (Professor & Project Head, AMPICS)"],
        ["Principal / Head", "Prof. C. D. Patel (Principal, AMPICS)"],
        ["System Architectural Pattern", "Model-View-Controller (MVC) with RESTful API Extensions"],
        ["Front-End Environment", "HTML5, Tailwind CSS, Flowbite Glassmorphism, JavaScript ES6+, React 19, Chart.js"],
        ["Back-End Framework", "Python 3.12+, Flask WSGI Framework, Werkzeug Security, Jinja2 Engine"],
        ["Database Management System", "MySQL Server 8.0 / MariaDB 10.4 (InnoDB Engine, utf8mb4) & Flask-SQLAlchemy ORM"],
        ["Authentication & Security", "Role-Based Access Control (RBAC), Scrypt Password Hashing, CSRF Defense Tokens"],
        ["Notification & Mailing Engine", "SMTP TLS Email Dispatch (Port 587) with Transactional Logging"],
        ["Target Beneficiaries", "College Administrators, Academic Faculty Members, and Enrolled Students"]
    ]
    tbl_pp = doc.add_table(rows=1, cols=2)
    style_table(tbl_pp, [2.3, 3.97], headers_pp, pp_data)

    add_sec_heading("1.2 About the Organization")
    add_p(
        "Ganpat University (GNU) is a premier state private university established in 2005 under Gujarat State Legislative Act No. 19 of 2005, recognized by the University Grants Commission (UGC). Spread across 300 acres of lush green campus at Ganpat Vidyanagar, Mehsana, the university is renowned for its industry-linked academic programs, state-of-the-art technological infrastructure, and commitment to holistic technical education."
    )
    add_p(
        "Acharya Motibhai Patel Institute of Computer Studies (AMPICS) is a constituent institute of Ganpat University dedicated to excellence in computer applications, information technology, and software development education. AMPICS offers undergraduate and postgraduate programs, including the Master of Computer Applications (MCA), Bachelor of Computer Applications (BCA), and specialized research programs."
    )
    add_bullet(" To nurture innovative, socially responsible, and technically proficient computing professionals capable of addressing evolving global technology challenges.", "Vision of AMPICS: ")
    add_bullet(" To deliver high-quality, practical computing education through hands-on project-based pedagogy, industry collaboration, state-of-the-art laboratory infrastructure, and continuous academic assessment.", "Mission of AMPICS: ")
    add_bullet(" Ensuring students gain comprehensive end-to-end exposure to modern full-stack development, database architecture, agile methodologies, and real-world domain engineering.", "System Development Project (SDP) Philosophy: ")

    doc.add_page_break()

    add_chapter_heading("Chapter - 2 SYSTEM STUDY AND ANALYSIS")

    add_sec_heading("2.1 Problem Statement")
    add_p(
        "Contemporary educational institutions face severe operational friction when administering student cohorts through disparate, manual, or semi-automated systems. The primary bottlenecks identified during domain investigation include:"
    )
    add_bullet("Daily session registers are kept on physical paper sheets or unlinked local spreadsheets. Tabulating aggregate attendance percentages at the close of the semester requires dozens of faculty hours and is inherently susceptible to mathematical error.", "1. Fragmented Attendance Tabulation: ")
    add_bullet("Students whose attendance drops below the statutory 75% regulatory threshold are typically identified only at the conclusion of the term, leaving zero window for remedial counseling or timely guardian notification.", "2. Absence of Real-Time Low-Attendance Warnings: ")
    add_bullet("Midterm examination and internal continuous assessment marks are compiled on standalone spreadsheets, causing significant delays in grade publishing, student feedback loops, and SGPA compilation.", "3. Inefficient CIE & Grade Computation: ")
    add_bullet("Tuition fee collection and clearance status are tracked through manual cashier registers, leading to long queues, delayed fee reconciliation, lost vouchers, and lack of real-time administrative auditing.", "4. Opaque Fee Reconciliation: ")
    add_bullet("Physical leave application slips submitted by students are prone to misplacement, lack chronological tracking, and hinder faculty awareness of legitimate student absences.", "5. Paper-Based Leave Processing: ")
    add_bullet("Institutions lack diagnostic pre-test and post-test analytics tools to quantify topic-wise learning velocity or prepare students for competitive campus placement drives.", "6. Absence of Diagnostic Learning Analytics: ")

    add_sec_heading("2.2 Existing System Drawbacks")
    add_p(
        "The prevailing legacy workflow across many collegiate departments relies on a combination of physical logbooks, bulletin boards, and standalone offline files. A detailed examination reveals the following critical shortcomings:"
    )
    add_bullet("Student personal records, fee payment slips, attendance rolls, and exam scores are stored across disconnected files, resulting in synchronization anomalies and duplicated records.", "• Data Redundancy and Lack of Centralization: ")
    add_bullet("Faculty members dedicate substantial instructional time to non-teaching clerical tasks such as manual roll calls, score compilation, and physical report card drafting.", "• High Administrative Workload on Educators: ")
    add_bullet("College administrators have no centralized visual dashboard to monitor institutional key performance indicators (KPIs), daily attendance health, department-wise marks trends, or fee collection status in real time.", "• Lack of Real-Time Institutional Insights: ")
    add_bullet("Paper circulars pinned to bulletin boards often go unnoticed by commuting students, causing critical deadlines for exams, fee payments, and events to be missed.", "• Delayed Institutional Communication: ")
    add_bullet("Interventions for academically struggling students occur only after semester end-exam failures have already transpired.", "• Purely Reactive Remedial Mechanisms: ")

    add_sec_heading("2.3 Proposed System")
    add_p(
        "The proposed Smart College Analytics System (SCAS) replaces disparate paper-based workflows with a unified, role-governed cloud-ready web portal. It bridges administrative governance, academic instruction, and student self-service into an integrated ecosystem:"
    )
    add_bullet("Three dedicated, tailored dashboards for College Administrators, Academic Faculty Members, and Enrolled Students.", "• Unified Role-Based Portals: ")
    add_bullet("Real-time digital class register with one-click full-batch marking, dynamic calculation of attendance percentages, and automatic warning indicators for attendance below 75%.", "• Automated Attendance Tracking: ")
    add_bullet("Instant computation of continuous internal evaluations, grade points, and semester SGPA/CGPA with instant printable transcript generation.", "• Continuous Internal Evaluation (CIE) Automation: ")
    add_bullet("Simulated digital fee payment interface featuring instant receipt generation (`REC-XXXXX-CSV`), automated fee balance tracking, and administrative revenue summaries.", "• Real-Time Fee Management: ")
    add_bullet("Online leave submission with chronological date validation and instant faculty approval/rejection workflows.", "• Paperless Leave Management: ")
    add_bullet("Pre-test and post-test diagnostic evaluations measuring student knowledge progression before and after curriculum delivery, augmented by predictive dropout risk alerts.", "• Diagnostic Learning Telemetry & AI Alerts: ")

    add_subsec_heading("2.3.1 Advantages / Comparison Study")
    add_p(
        "The table below contrasts the legacy manual workflow against the automated, data-driven architecture of the proposed SCAS platform:"
    )

    headers_comp = ["Workflow / Functional Domain", "Legacy Manual System", "Proposed SCAS Platform"]
    comp_data = [
        ["Attendance Tracking", "Paper rolls, manual end-of-semester compilation; prone to mathematical error.", "Instant digital register, automated <75% low attendance warning banners, CSV export."],
        ["Marks & SGPA Processing", "Manual spreadsheets, slow grading cycles, high risk of calculation mistakes.", "Automated CIE tabulation, instant SGPA/CGPA calculation, dynamic Chart.js grade progression graphs."],
        ["Notice Broadcasting", "Physical paper flyers on bulletin boards; low visibility and easily missed.", "Digital Notice Board with instant priority tags ('High', 'Urgent'), attachments, and SMTP email alerts."],
        ["Leave Applications", "Paper forms submitted in person; frequent misplacement and delayed review.", "Online submission, chronological date checks, real-time faculty approval dashboard."],
        ["Fee Accounting", "Manual ledgers, long bank queues, manual receipt issuance, audit discrepancies.", "Real-time fee status tracking (Paid/Pending), automated receipt generation, idempotent payment simulation."],
        ["Diagnostic Learning", "None; evaluations limited to high-stakes midterm/final exams.", "Pre-test vs. Post-test module quantifying learning gain, topic mastery taxonomy, and placement readiness."],
        ["Dropout Prevention", "Purely reactive; failures detected only after final semester marksheets.", "Proactive AI risk model (45% attendance + 55% academic scores) flagging vulnerable students early."],
        ["Security & Auditability", "Physical files vulnerable to loss, damage, and unauthorized viewing.", "Role-Based Access Control (RBAC), Scrypt password hashing, CSRF defense, and database audit timestamps."]
    ]
    tbl_comp = doc.add_table(rows=1, cols=3)
    style_table(tbl_comp, [1.8, 2.2, 2.27], headers_comp, comp_data)

    add_image_figure("scas_vs_old_system_infographic.png", "Comparative System Workflow: Legacy Manual Operations vs. Proposed SCAS Platform", width_inches=6.0)

    add_subsec_heading("2.3.2 Modules (with short description)")
    add_p(
        "SCAS is partitioned into modular subsystems adhering to separation of concerns and high cohesion:"
    )

    modules_list = [
        ("1. Authentication & RBAC Module: ", "Manages user identity verification via username or institutional email. Enforces Role-Based Access Control (`admin`, `faculty`, `student`), Scrypt cryptographic password hashing, and URL-safe password reset tokens with a 1-hour expiration lifespan."),
        ("2. Administrator Management Module: ", "Central executive portal providing macro-level institutional visibility. Enables user provisioning (individual & batch CSV upload), course and cohort management, subject curriculum allocation, fee audit oversight, and institutional notice broadcasting."),
        ("3. Faculty Instruction Module: ", "Equips teachers with daily session attendance marking, continuous internal evaluation (CIE) score logging, syllabus lecture uploads, student academic risk monitoring, and leave application reviews."),
        ("4. Student Self-Service Module: ", "Personal academic portal allowing students to review subject-wise attendance percentages, inspect midterm scores and SGPA/CGPA transcripts, download fee payment receipts, apply for institutional leave, and review notices."),
        ("5. Diagnostic Assessment Module (Pre-Test & Post-Test): ", "Administers multiple-choice diagnostic tests prior to and following instructional units. Automatically grades attempts, calculates percentage gain, categorizes mastery levels (Beginner, Intermediate, Mastered), and feeds telemetry to the analytics dashboard."),
        ("6. Fee Payment & Reconciliation Module: ", "Tracks tuition balances, fee clearance status (Paid/Pending), generates unique receipt identifiers (`REC-XXXXX-CSV`), and provides revenue aggregation graphs for administrators."),
        ("7. Paperless Leave Management Module: ", "Processes medical, casual, and duty leave requests with inclusive date validation, applicant justifications, and real-time faculty approval or rejection actions."),
        ("8. LMS & Lecture Material Module: ", "Enables educators to upload instructional lesson plans, lecture notes, external video resources, and track syllabus coverage across academic units."),
        ("9. Predictive Academic Risk & Analytics Module: ", "Applies weighted heuristics (45% attendance deficit + 55% academic exam deficit) to classify students into High, Medium, and Low academic risk for early remedial counseling.")
    ]
    for mod_title, mod_desc in modules_list:
        add_p(mod_desc, bold_prefix=mod_title)

    doc.add_page_break()

    add_chapter_heading("Chapter - 3 DEVELOPMENT ENVIRONMENTS")

    add_sec_heading("3.1 Hardware Requirement")
    add_p(
        "The Smart College Analytics System is architected to operate efficiently on standard computing hardware for development, testing, and production deployment:"
    )

    headers_hw = ["Component / Node", "Development Environment", "Recommended Production Server"]
    hw_data = [
        ["Processor (CPU)", "Intel Core i5 / AMD Ryzen 5 (4 Cores, 2.5 GHz+)", "Intel Xeon / AMD EPYC (8+ Cores, 3.0 GHz+)"],
        ["System Memory (RAM)", "8 GB DDR4 / DDR5 RAM", "16 GB to 32 GB ECC Registered RAM"],
        ["Persistent Storage", "256 GB NVMe Solid State Drive (SSD)", "512 GB NVMe SSD with RAID-1 Mirroring"],
        ["Network Interface", "100 Mbps / 1 Gbps Ethernet or Wi-Fi", "1 Gbps / 10 Gbps Dedicated Uplink"],
        ["Display Resolution", "1920 × 1080 (Full HD) Monitor", "Headless Server Architecture (CLI / SSH)"],
        ["Client Access Devices", "Standard Laptops, Desktops, Tablets, Smartphones (Min 2 GB RAM, Modern Browser)"]
    ]
    tbl_hw = doc.add_table(rows=1, cols=3)
    style_table(tbl_hw, [1.8, 2.2, 2.27], headers_hw, hw_data)

    add_sec_heading("3.2 Software Requirement")
    add_p(
        "The software stack integrates proven open-source technologies, ensuring platform independence, high concurrency, and zero software licensing overhead:"
    )

    headers_sw = ["Software Layer / Component", "Technology / Tool Utilized", "Operational Role & Version"]
    sw_data = [
        ["Operating System", "Microsoft Windows 11 / Linux Ubuntu 22.04 LTS", "Host operating systems for development and deployment."],
        ["Programming Runtime", "Python 3.12+ (64-bit)", "Core server-side programming language and runtime."],
        ["Web Application Framework", "Flask 3.1.1 (WSGI Framework)", "Lightweight, modular Python web micro-framework."],
        ["Database Management System", "MySQL Server 8.0 / MariaDB 10.4", "Relational database server hosting normalized institutional schema."],
        ["Database ORM Layer", "Flask-SQLAlchemy 3.1.1 (SQLAlchemy 2.0)", "Object-Relational Mapping providing object abstraction and joins."],
        ["Database Driver", "PyMySQL 1.1.0", "Pure-Python MySQL client library with connection pooling."],
        ["Front-End Styling & UI", "Tailwind CSS 3.4 & Flowbite Glassmorphism", "Utility-first responsive CSS framework with responsive grids."],
        ["Client Data Visualization", "Chart.js 4.4 & Canvas API", "Interactive rendering of line charts, donut charts, and gauges."],
        ["Security & Cryptography", "Werkzeug Security (Scrypt Hashing)", "Cryptographic password hashing and URL token generation."],
        ["Mailing & Notifications", "Python smtplib & email.mime (TLS 587)", "Automated welcome credentials and low-attendance alert emails."],
        ["Integrated Development Environment", "Visual Studio Code (VS Code)", "Source code editing, debugging, and terminal execution."],
        ["API & Verification Testing", "Postman & Python unittest", "REST API endpoint verification and automated test execution."],
        ["Client Web Browsers", "Google Chrome, Mozilla Firefox, Microsoft Edge", "Modern HTML5/CSS3/ES6+ compliant browsers."]
    ]
    tbl_sw = doc.add_table(rows=1, cols=3)
    style_table(tbl_sw, [1.8, 2.2, 2.27], headers_sw, sw_data)

    add_sec_heading("3.3 Programming Environment")

    add_subsec_heading("3.3.1 About Front-End")
    add_p(
        "The user presentation layer is designed with a mobile-first, responsive approach ensuring seamless access across desktop computers, tablets, and smartphones. Key elements include:"
    )
    add_bullet("Semantically structured markup leveraging HTML5 forms, native date-pickers, modals, and accessibility standards.", "• HTML5 & Jinja2 Template Engine: ")
    add_bullet("Utility-first styling with custom glassmorphic styling cards (`backdrop-blur-md`), deep slate palettes, responsive flexboxes, and CSS grid layouts.", "• Tailwind CSS & Flowbite: ")
    add_bullet("Modular client-side scripting facilitating asynchronous AJAX submissions, dynamic DOM manipulation, real-time input validation, and modal toggling.", "• JavaScript (ES6+): ")
    add_bullet("High-performance canvas rendering delivering interactive GPA progression trendlines, attendance percentage donut gauges, and diagnostic pre/post test radar charts.", "• Chart.js Visualizations: ")
    add_bullet("Crisp, scalable vector iconography embedded across navigation menus, status badges, and action buttons.", "• Feather / Lucide Icons: ")

    add_subsec_heading("3.3.2 About Back-End")
    add_p(
        "The server-side application layer is powered by Python 3.12 and the Flask WSGI micro-framework, structured around clean architectural principles:"
    )
    add_bullet("The application is partitioned into distinct Blueprints (`auth`, `admin`, `faculty`, `student`) with dedicated route controllers, templates, and static assets.", "• Modular Blueprint Architecture: ")
    add_bullet("Database interactions are abstracted via SQLAlchemy ORM models, ensuring full protection against SQL injection attacks, enforcing foreign key cascades, and simplifying relational queries.", "• Flask-SQLAlchemy (ORM): ")
    add_bullet("Passphrases are secured using the Scrypt key derivation algorithm with salt, rendering hashes computationally impervious to rainbow table attacks.", "• Cryptographic Security: ")
    add_bullet("Role authorization is enforced via custom decorators (`@login_required`, `@role_required(['admin', 'faculty', 'student'])`), strictly segregating access boundaries.", "• Role-Based Access Control (RBAC): ")
    add_bullet("Background transactional email dispatching using TLS encryption transmits temporary credentials and low-attendance warnings with local fallback logging.", "• Transactional SMTP Emailing: ")

    doc.add_page_break()

    add_chapter_heading("Chapter - 4 SYSTEM DESIGN AND DEVELOPMENT")

    add_sec_heading("4.1 Time line chart (Gantt chart)")
    add_p(
        "The project development followed a structured 16-week software development lifecycle spanning MCA Semester III. The timeline was divided into six key phases: Requirements Analysis, Database & System Design, Core Module Coding, Predictive Engine & Assessment Integration, System Testing, and Final Documentation."
    )

    headers_sched = ["Phase No.", "Development Phase / Activity", "Duration", "Milestone Deliverables"]
    sched_data = [
        ["Phase 1", "Requirements Elicitation & Domain Study", "Weeks 1 – 2", "SRS Document, Stakeholder Interviews, Feasibility Report"],
        ["Phase 2", "System Architecture & Relational Schema Design", "Weeks 3 – 5", "Normalized ER Diagram, Data Dictionary, UML Models"],
        ["Phase 3", "Backend Core REST API & ORM Implementation", "Weeks 6 – 9", "Flask Blueprints, Authentication, User Models, DB Migrations"],
        ["Phase 4", "Frontend UI Engineering & Dashboard Integration", "Weeks 10 – 12", "Responsive Templates, Chart.js Visuals, Attendance Register"],
        ["Phase 5", "Assessment Module & Predictive Heuristics Tuning", "Weeks 13 – 14", "Pre/Post Test Engine, AI Dropout Heuristics, Payment Vouchers"],
        ["Phase 6", "System Verification, Testing & Final Deployment", "Weeks 15 – 16", "Automated Unittest Suite, Final Documentation, Presentation"]
    ]
    tbl_sched = doc.add_table(rows=1, cols=4)
    style_table(tbl_sched, [0.8, 2.2, 1.1, 2.17], headers_sched, sched_data)

    add_image_figure("scas_timeline_chart.png", "Project Development Schedule & 16-Week Gantt Timeline Chart", width_inches=6.0)

    add_sec_heading("4.2 Data Dictionary")
    add_p(
        "The SCAS database (`scas_db`) is architected with 13 normalized relational tables utilizing the MySQL InnoDB engine. Strict foreign key constraints with cascading deletes are enforced to maintain complete referential integrity. Below are the comprehensive specifications for each entity:"
    )

    DATA_DICT_SPEC = [
        {
            "num": "4.2.1", "name": "scas_users", "img": "slide_17_img_2.png",
            "desc": "Stores core authentication credentials, user identity profiles, role-based access control (RBAC), and account creation timestamps for administrative, faculty, and student users.",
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
            "num": "4.2.2", "name": "scas_courses", "img": "slide_18_img_2.png",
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
            "num": "4.2.3", "name": "scas_batches", "img": "slide_19_img_2.png",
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
            "num": "4.2.4", "name": "scas_faculty_profiles", "img": "slide_20_img_2.png",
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
            "num": "4.2.5", "name": "scas_student_profiles", "img": "slide_21_img_2.png",
            "desc": "Stores student enrollment profiles, university roll numbers, cohort batch links, course allocations, and contact details.",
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
            "num": "4.2.6", "name": "scas_subjects", "img": "slide_22_img_2.png",
            "desc": "Stores curriculum subjects, subject course codes, degree course mappings, and assigned faculty educator references.",
            "pk": "id", "fk": "course_id, faculty_id", "constraints": "code (UNIQUE, NOT NULL), course_id (NOT NULL), faculty_id (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique subject record identifier."],
                ["2", "name", "VARCHAR(100)", "NOT NULL", "Full subject name (e.g., 'Data Structures & Algorithms')."],
                ["3", "code", "VARCHAR(20)", "UNIQUE, NOT NULL", "Subject code (e.g., 'MCA-102', 'MCA-301')."],
                ["4", "course_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_courses(id) ON DELETE CASCADE."],
                ["5", "faculty_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_faculty_profiles(id) ON DELETE RESTRICT."]
            ]
        },
        {
            "num": "4.2.7", "name": "scas_enrollments", "img": "slide_23_img_2.png",
            "desc": "Stores student subject registrations and enrollment timestamps, linking students to curriculum courses.",
            "pk": "id", "fk": "student_id, subject_id", "constraints": "UNIQUE KEY (student_id, subject_id)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique enrollment transaction identifier."],
                ["2", "student_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_student_profiles(id) ON DELETE CASCADE."],
                ["3", "subject_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_subjects(id) ON DELETE CASCADE."],
                ["4", "enrolled_at", "DATETIME", "NOT NULL, DEFAULT NOW", "Timestamp when subject registration was confirmed."]
            ]
        },
        {
            "num": "4.2.8", "name": "scas_attendance", "img": "slide_24_img_2.png",
            "desc": "Stores daily session attendance logs, date of instruction, presence status, and composite uniqueness.",
            "pk": "id", "fk": "student_id, subject_id", "constraints": "UNIQUE KEY (student_id, subject_id, date), status IN ('Present', 'Absent')",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique attendance log record identifier."],
                ["2", "student_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_student_profiles(id) ON DELETE CASCADE."],
                ["3", "subject_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_subjects(id) ON DELETE CASCADE."],
                ["4", "date", "DATE", "NOT NULL", "Calendar date on which classroom lecture occurred."],
                ["5", "status", "VARCHAR(10)", "NOT NULL", "Attendance classification: 'Present' or 'Absent'."]
            ]
        },
        {
            "num": "4.2.9", "name": "scas_marks", "img": "slide_25_img_2.png",
            "desc": "Stores continuous internal evaluation (CIE) scores, assessment types, obtained marks, and maximum benchmarks.",
            "pk": "id", "fk": "student_id, subject_id", "constraints": "exam_type (NOT NULL), marks_obtained (NOT NULL), max_marks (NOT NULL)",
            "cols": [
                ["1", "id", "INT(11)", "PK, AUTO_INCREMENT", "Unique internal marks record identifier."],
                ["2", "student_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_student_profiles(id) ON DELETE CASCADE."],
                ["3", "subject_id", "INT(11)", "FK, NOT NULL", "Foreign key referencing scas_subjects(id) ON DELETE CASCADE."],
                ["4", "exam_type", "VARCHAR(50)", "NOT NULL", "Evaluation type: 'Midterm 1', 'Midterm 2', 'Assignment', 'Final Exam'."],
                ["5", "marks_obtained", "FLOAT", "NOT NULL", "Numeric score achieved by student in the assessment."],
                ["6", "max_marks", "FLOAT", "NOT NULL", "Maximum benchmark marks for this examination type."]
            ]
        },
        {
            "num": "4.2.10", "name": "scas_results", "img": "slide_26_img_2.png",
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
            "num": "4.2.11", "name": "scas_test_assessments", "img": "slide_27_img_2.png",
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
            "num": "4.2.12", "name": "scas_fee_payments", "img": "slide_28_img_2.png",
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
            "num": "4.2.13", "name": "scas_leave_applications", "img": "slide_29_img_2.png",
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
        add_subsec_heading(f"{item['num']} Table: `{item['name']}`")
        add_p(f"Functional Purpose: {item['desc']}")
        add_bullet(f"Primary Key: {item['pk']}  |  Foreign Keys: {item['fk']}", "Key Constraints: ")
        add_bullet(item['constraints'], "Integrity Rules: ")

        add_image_figure(item['img'], f"Data Dictionary Specification Card – `{item['name']}`", width_inches=5.8)

        t_col = doc.add_table(rows=1, cols=5)
        headers_tbl = ["No.", "Field Name", "Data Type", "Constraints", "Description"]
        style_table(t_col, [0.5, 1.4, 1.1, 1.4, 1.87], headers_tbl, item['cols'])

    add_sec_heading("4.3 E-R Diagram")
    add_p(
        "The Entity-Relationship (ER) Diagram models the relational architecture of the Smart College Analytics System (`scas_db`). It visualizes the associations, multiplicities, and foreign key constraints linking academic programs, batches, user profiles, faculty assignments, attendance ledgers, examination marks, and diagnostic assessments:"
    )
    add_bullet("One academic Course contains multiple Batches (1:N) and multiple curriculum Subjects (1:N).", "• Course Hierarchy: ")
    add_bullet("A single User record links to exactly one specialized profile (1:1 with StudentProfile or FacultyProfile) determined by the `role` attribute.", "• User Polymorphism: ")
    add_bullet("A StudentProfile links to multiple Attendance records (1:N), Marks entries (1:N), Semester Results (1:N), Diagnostic Test Assessments (1:N), and Fee Payments (1:N).", "• Student Transaction Ledgers: ")
    add_bullet("A FacultyProfile is assigned to multiple curriculum Subjects (1:N), enabling educators to mark attendance and input assessment scores exclusively for their allocated subjects.", "• Faculty Subject Mapping: ")
    add_bullet("Deleting a student or course cascades automatically across dependent marks, attendance, and fee ledgers, preventing orphaned database records.", "• Referential Integrity & Cascades: ")

    add_image_figure("scas_er_diagram.png", "Comprehensive Entity-Relationship (ER) Diagram of Smart College Analytics System", width_inches=6.2)

    add_sec_heading("4.4 User Modeling Language Diagrams")
    add_p(
        "UML modeling provides standard architectural representations capturing both behavioral and structural facets of the system across the three primary user actors: Administrator, Faculty Member, and Enrolled Student."
    )

    add_subsec_heading("4.4.1 Use Case Diagrams")
    add_p(
        "Use Case diagrams articulate functional interactions between system actors and business use cases across role boundaries:"
    )
    add_bullet("User account provisioning, batch CSV student upload, course/batch creation, subject allocation, fee ledger auditing, and notice broadcasting.", "• Administrator Actor: ")
    add_bullet("Daily session attendance register marking, continuous internal marks entry, lecture material upload, student academic risk monitoring, and leave application review.", "• Faculty Actor: ")
    add_bullet("Personal dashboard viewing, attendance percentage checking, midterm/final SGPA marksheet inspection, simulated fee payment, leave requests, and diagnostic pre/post tests.", "• Student Actor: ")

    add_image_figure("scas_usecase_diagram.png", "Overall System Use Case Diagram Illustrating Actor Boundaries & Core Functions", width_inches=5.8)
    add_image_figure("slide_32_img_2.png", "Detailed Actor Interaction & Subsystem Use Case Flow", width_inches=5.8)

    add_subsec_heading("4.4.2 Activity Diagrams")
    add_p(
        "The Activity Diagram models sequential and conditional operational workflows from user login to automated evaluation, risk alerts, and grade sheet generation:"
    )
    add_bullet("Validates credentials via Scrypt; routes traffic dynamically to `/admin`, `/faculty`, or `/student` dashboards.", "• Authentication Gateway: ")
    add_bullet("Allows faculty to mark Present/Absent, recalculates aggregate attendance, and triggers automated low-attendance warnings (<75%).", "• Attendance Logging Cycle: ")
    add_bullet("Accepts raw marks, checks boundary conditions (0 <= marks <= max_marks), updates GPA, and executes predictive risk heuristics.", "• Marks Entry & Risk Evaluation: ")

    add_image_figure("scas_activity_diagram.png", "Activity Diagram Depicting Operational Gateways, Decision Branching, and Analytics", width_inches=6.0)

    add_subsec_heading("4.4.3 Sequence Diagrams")
    add_p(
        "The Sequence Diagram captures chronological message flows between client browsers, Flask controller blueprints, SQLAlchemy ORM, and the persistent MySQL database during authentication, attendance submission, and risk alert generation:"
    )

    add_image_figure("scas_sequence_diagram.png", "Sequence Diagram Showing Chronological Object Messages & DB Commit Transactions", width_inches=6.0)

    add_subsec_heading("4.4.4 Collaboration Diagrams")
    add_p(
        "The Collaboration (Communication) Diagram emphasizes structural links between participating objects, showing message numbers that reflect transactional order during student registration, attendance logging, and fee reconciliation:"
    )

    add_image_figure("scas_collaboration_diagram.png", "Collaboration Diagram Illustrating Object Communication Links & Numbered Calls", width_inches=6.0)

    add_subsec_heading("4.4.5 Class Diagrams")
    add_p(
        "The Class Diagram models the domain object structure, documenting entity attributes, method signatures, visibility modifiers (`+` public, `-` private), and relational multiplicities (`1..*`, `0..1`):"
    )

    add_image_figure("scas_class_diagram.png", "Class Diagram Documenting Domain Entities, Model Attributes, and Association Multiplicities", width_inches=6.2)

    add_sec_heading("4.5 Input Design")
    add_p(
        "Input design prioritizes ergonomic data entry, minimal keystrokes, and multi-tier defensive validation. All input interfaces enforce client-side constraints as well as server-side validation to eliminate invalid data:"
    )

    INPUT_SCREENS = [
        {
            "title": "4.5.1 Authentication & Portal Login Screen (`login.html`)",
            "img": "slide_36_img_2.png",
            "desc": "Unified login gateway for Administrators, Faculty, and Students with automatic role-based redirection to `/admin`, `/faculty`, or `/student`.",
            "fields": [
                ["username / email", "Text Box", "VARCHAR(120)", "YES", "Accepts unique username or email address."],
                ["password", "Password Box", "VARCHAR(255)", "YES", "Masked characters; verified via Scrypt hash."],
                ["remember_me", "Checkbox", "BOOLEAN", "NO", "Preserves Flask session cookie across restart."],
                ["csrf_token", "Hidden Field", "VARCHAR(64)", "YES", "Synchronizer Token Pattern CSRF prevention."]
            ]
        },
        {
            "title": "4.5.2 User Account Creation & Credential Dispatch (`admin/users.html`)",
            "img": "slide_37_img_2.png",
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
            "img": "slide_38_img_2.png",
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
            "img": "slide_39_img_2.png",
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
            "img": "slide_40_img_2.png",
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
            "img": "slide_41_img_2.png",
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
        add_subsec_heading(scr["title"])
        add_p(f"Functional Purpose: {scr['desc']}")
        add_image_figure(scr["img"], f"Input Screen Interface – {scr['title']}", width_inches=5.8)
        t_inp = doc.add_table(rows=1, cols=5)
        headers_inp = ["Field Name", "UI Control", "Data Type", "Req?", "Validation Rules & Constraints"]
        style_table(t_inp, [1.4, 1.1, 1.0, 0.6, 2.17], headers_inp, scr["fields"])

    add_sec_heading("4.6 Output Design")
    add_p(
        "The output design of SCAS incorporates multi-channel deliverables: interactive real-time dashboards, predictive AI risk alerts, official printable transcripts, fee payment receipts, and automated transactional emails:"
    )

    OUTPUT_SCREENS = [
        {
            "title": "4.6.1 Executive Administrator Analytics Dashboard (`admin/dashboard.html`)",
            "img": "slide_42_img_2.png",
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
            "img": "slide_43_img_2.png",
            "desc": "Predictive academic decision console classifying students into High, Medium, or Low academic risk using weighted decision heuristics.",
            "components": [
                ["High Academic Risk", "Score >= 65.0", "RED BADGE", "Urgent 1-on-1 counseling & guardian warning dispatch."],
                ["Medium Academic Risk", "40.0 <= Score < 65.0", "YELLOW BADGE", "Targeted tutorial assignments & remedial lab sessions."],
                ["Low Academic Risk", "Score < 40.0", "GREEN BADGE", "Standard academic progression & honors project mentoring."]
            ]
        },
        {
            "title": "4.6.3 Student Academic Portal Dashboard (`student/dashboard.html`)",
            "img": "slide_44_img_2.png",
            "desc": "Student self-service dashboard highlighting aggregate attendance percentage, low attendance warnings (<75%), upcoming classes, and recent test results.",
            "components": [
                ["Attendance Gauge", "Percentage Donut", "scas_attendance", "Dynamic overall attendance; alerts if < 75%."],
                ["CGPA Summary Card", "Numeric Stat / 10.0", "scas_results", "Current Cumulative Grade Point Average."],
                ["Active Notices Tile", "Badge & Excerpt", "scas_notices", "Institutional circulars and exam deadlines."],
                ["Assessment Growth", "Line / Radar Chart", "scas_test_assessments", "Pre-test vs Post-test score progression."]
            ]
        },
        {
            "title": "4.6.4 Semester Grade Sheet & SGPA/CGPA Transcript (`student/results.html`)",
            "img": "slide_45_img_2.png",
            "desc": "Formal printable semester marksheet transcript displaying subject-wise continuous evaluation, final exam scores, credits, and computed SGPA/CGPA.",
            "components": [
                ["Subject Results Table", "Tabular Grid", "scas_results, subjects", "Subject name, credits, internal marks, grade point."],
                ["SGPA Indicator", "Numeric Metric", "scas_results (weighted)", "Semester Grade Point Average: Σ(C_i * G_i) / Σ(C_i)."],
                ["Print Layout CSS", "Print Stylesheet", "A4 Formatted View", "Clean black-and-white print styling without navbars."]
            ]
        },
        {
            "title": "4.6.5 Official Fee Clearance Payment Receipt Voucher",
            "img": "slide_46_img_2.png",
            "desc": "Official institutional payment receipt generated upon successful fee clearance, complete with unique sequence number, timestamp, and audit trail.",
            "components": [
                ["Receipt No.", "Unique Identifier", "scas_fee_payments", "Format: `REC-MCA24005-CSV`."],
                ["Transaction Reference", "Banking Reference", "scas_fee_payments", "Format: `TXN-984712-SUCCESS`."],
                ["Clearance Status", "Status Badge", "scas_fee_payments", "Clearance state: 'PAID' (Green Badge)."]
            ]
        }
    ]

    for scr in OUTPUT_SCREENS:
        add_subsec_heading(scr["title"])
        add_p(f"Deliverable Purpose: {scr['desc']}")
        add_image_figure(scr["img"], f"Output Deliverable Screen – {scr['title']}", width_inches=5.8)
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

    add_chapter_heading("Chapter - 5 SYSTEM TESTING")

    add_sec_heading("5.1 System Testing")
    add_p(
        "To ensure absolute stability, security, and referential integrity across the SCAS application, a multi-phase testing strategy was implemented adhering to ISO/IEC 25010 software quality standards:"
    )
    add_bullet("Testing individual Flask route functions, password hashing mechanisms, and ORM model constraints in isolation using Python's `unittest` framework.", "1. Unit Testing: ")
    add_bullet("Validating interaction between Blueprints, database transactions, email dispatchers, and template filters.", "2. Integration Testing: ")
    add_bullet("End-to-end verification of user journeys (e.g., student registration -> automated welcome email -> login -> attendance logging -> fee payment -> transcript generation).", "3. System & Functional Testing: ")
    add_bullet("Testing unauthorized access attempts to verify `@role_required` decorators strictly block students from admin/faculty routes.", "4. Security & RBAC Testing: ")
    add_bullet("Executing automated regression test suites on every codebase change using an in-memory SQLite test database.", "5. Regression Testing: ")

    add_subsec_heading("5.1.1 Output Testing")
    add_p(
        "Output testing verified that all dynamically generated reports, visual charts, fee vouchers, and downloadable files render with complete mathematical accuracy and visual clarity:"
    )
    add_bullet("Tested calculations across 5 subjects with variable credits; verified exact alignment with university grading formula `SGPA = Σ(Credits × GradePoint) / Σ(Credits)`.", "• SGPA / CGPA Compilation Accuracy: ")
    add_bullet("Validated that total sessions attended divided by total conducted sessions produces exact percentages with appropriate color coding (Red <75%, Green >=75%).", "• Attendance Aggregate Percentages: ")
    add_bullet("Ensured that fee payments generate non-repeating receipt identifiers (`REC-XXXXX-CSV`) with accurate student roll numbers, transaction stamps, and clearance status.", "• Fee Receipt Generation: ")
    add_bullet("Verified that Chart.js canvas elements accurately plot marks trends, semester progressions, and pre/post test velocity without UI clipping.", "• Dynamic Chart Rendering: ")

    add_subsec_heading("5.1.2 Validation and Verification Testing")
    add_p(
        "The table below documents 12 core test cases executed against the system during formal quality verification, covering authentication, data entry boundaries, RBAC security, and database transactions:"
    )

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
    tbl_tc = doc.add_table(rows=1, cols=6)
    style_table(tbl_tc, [0.6, 1.3, 1.2, 1.2, 1.37, 0.6], headers_tc, test_cases_data)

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
        "Automated Verification Status: 100% Core System Workflows Fully Operational.",
        "AUTOMATED TEST EXECUTION LOG (verify_system.py)"
    )

    doc.add_page_break()

    add_chapter_heading("Chapter - 6 CONCLUSION AND FUTURE ENHANCEMENT")

    add_sec_heading("6.1 Conclusion")
    add_p(
        "The Smart College Analytics System (SCAS) has been successfully designed, architected, and implemented as an enterprise-grade academic management, continuous assessment, and predictive analytics portal for higher education institutions. The project achieved all functional and technical objectives set forth by the Department of Computer Science & Applications, Acharya Motibhai Patel Institute of Computer Studies, Ganpat University:"
    )
    add_bullet("Replaced manual paper registers and standalone spreadsheets with a unified, centralized MySQL relational database (`scas_db`).", "1. Complete Administrative Paperless Transition: ")
    add_bullet("Eliminated manual tabulation mistakes in internal marks and semester grade points through automated SGPA/CGPA computation.", "2. Mathematical Calculation Accuracy: ")
    add_bullet("Implemented the 45% attendance + 55% academic scores decision model, identifying struggling students weeks before final examinations.", "3. Proactive Dropout Risk Prevention: ")
    add_bullet("Provided paperless leave workflows, simulated online fee payments with instant vouchers, and automated credential dispatch via SMTP.", "4. Administrative Transparency & Efficiency: ")
    add_bullet("Enforced strict security protocols including Role-Based Access Control, Scrypt cryptographic hashing, and CSRF token defenses.", "5. Robust Enterprise Security: ")

    add_sec_heading("6.2 Future Enhancements")
    add_p(
        "To further extend the capabilities and institutional reach of SCAS, the following technological enhancements are proposed for future development phases:"
    )
    add_bullet("Developing native Android and iOS mobile applications using React Native or Flutter to provide real-time push notifications for timetable changes, attendance drops, and fee notices.", "1. Native Mobile Applications (iOS / Android): ")
    add_bullet("Replacing manual class register toggles with facial recognition cameras or RFID smart-card readers installed at lecture hall entry points for automatic contactless logging.", "2. Contactless Biometric & RFID Attendance: ")
    add_bullet("Integrating Large Language Models (LLMs) to analyze student test trends and provide personalized learning roadmaps and career job recommendations based on skill proficiencies.", "3. AI Career & Curriculum Recommendation Engine: ")
    add_bullet("Issuing tamper-proof academic transcripts and semester certificates anchored to a decentralized blockchain ledger for instant university employer verification.", "4. Blockchain-Verified Degree Credentials: ")
    add_bullet("Transitioning the database architecture to support multi-campus tenant isolation, allowing university systems with multiple constituent colleges to operate within a single cloud cluster.", "5. Multi-Campus SaaS Cloud Architecture: ")

    doc.add_page_break()

    add_chapter_heading("Chapter - 7 BIBLIOGRAPHY & REFERENCES")

    add_sec_heading("7.1 Books References")
    add_bullet("Pressman, Roger S., and Bruce R. Maxim. Software Engineering: A Practitioner's Approach. 9th ed., McGraw-Hill Education, 2020.", "1. ")
    add_bullet("Silberschatz, Abraham, Henry F. Korth, and S. Sudarshan. Database System Concepts. 7th ed., McGraw-Hill, 2019.", "2. ")
    add_bullet("Grinberg, Miguel. Flask Web Development: Developing Web Applications with Python. 2nd ed., O'Reilly Media, 2018.", "3. ")
    add_bullet("Banks, Alex, and Eve Porcello. Learning React: Modern Patterns for Developing React Apps. 2nd ed., O'Reilly Media, 2020.", "4. ")
    add_bullet("Sommerville, Ian. Software Engineering. 10th ed., Pearson, 2016.", "5. ")
    add_bullet("Elmasri, Ramez, and Shamkant B. Navathe. Fundamentals of Database Systems. 7th ed., Pearson, 2017.", "6. ")

    add_sec_heading("7.2 Web References")
    add_bullet("Flask Documentation (Version 3.1.x). Pallets Projects. https://flask.palletsprojects.com/", "1. ")
    add_bullet("SQLAlchemy 2.0 Documentation. SQLAlchemy Authors. https://docs.sqlalchemy.org/", "2. ")
    add_bullet("React Official Documentation. Meta Platforms Inc. https://react.dev/", "3. ")
    add_bullet("Tailwind CSS Documentation. Tailwind Labs Inc. https://tailwindcss.com/docs", "4. ")
    add_bullet("Chart.js Open Source Documentation. Chart.js Community. https://www.chartjs.org/docs/", "5. ")
    add_bullet("PyMySQL Database Driver Documentation. PyMySQL Community. https://pymysql.readthedocs.io/", "6. ")
    add_bullet("Ganpat University – Acharya Motibhai Patel Institute of Computer Studies (AMPICS). https://www.ganpatuniversity.ac.in/", "7. ")
    add_bullet("OWASP Foundation. Cross-Site Request Forgery (CSRF) Prevention & Password Storage Cheat Sheet. https://cheatsheetseries.owasp.org/", "8. ")
    add_bullet("Mozilla Developer Network (MDN). Web Technology for Developers. https://developer.mozilla.org/", "9. ")

    out_path1 = "d:\\SCAS-HG-OR\\scas-final\\SCAS_Project_Documentation_Final.docx"
    out_path2 = "d:\\SCAS-HG-OR\\SCAS_Project_Documentation_Final.docx"

    doc.save(out_path1)
    doc.save(out_path2)

    print(f"[SUCCESS] University Format Word Document generated successfully!")
    print(f" -> Output 1: {out_path1}")
    print(f" -> Output 2: {out_path2}")

if __name__ == '__main__':
    generate_scas_university_doc()
