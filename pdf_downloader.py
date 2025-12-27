# pdf_downloader.py
import io
from typing import Dict, List

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

from cgpa_calculator import Course  # uses the same dataclass

def build_pdf_report(
    student_name: str,
    program_name: str,
    semester_summary: List[dict],
    total_credits: float,
    final_cgpa: float,
    semesters: Dict[int, List[Course]],
) -> bytes:
    """Return PDF bytes for Streamlit download_button."""
    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)

    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("<b>Kathmandu University CGPA Report</b>", styles["Title"]))
    story.append(Spacer(1, 8))

    meta_parts = []
    if student_name.strip():
        meta_parts.append(f"Student: <b>{student_name.strip()}</b>")
    if program_name.strip():
        meta_parts.append(f"Program: <b>{program_name.strip()}</b>")
    if meta_parts:
        story.append(Paragraph(" | ".join(meta_parts), styles["Normal"]))
        story.append(Spacer(1, 10))

    # Summary table
    story.append(Paragraph("<b>Semester-wise Summary</b>", styles["Heading2"]))
    header = ["Semester", "Credits", "GPA (Sem)", "CGPA (Overall)"]
    rows = [header]
    for r in semester_summary:
        rows.append([
            str(r["semester"]),
            f'{r["credits"]:.2f}',
            f'{r["gpa"]:.3f}',
            f'{r["cgpa"]:.3f}',
        ])

    table = Table(rows, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("PADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(table)
    story.append(Spacer(1, 10))

    story.append(Paragraph(
        f"<b>Total Credits:</b> {total_credits:.2f} &nbsp;&nbsp;&nbsp; "
        f"<b>Final CGPA:</b> {final_cgpa:.3f}",
        styles["Normal"]
    ))
    story.append(Spacer(1, 14))

    # Detailed courses
    story.append(Paragraph("<b>Course Details</b>", styles["Heading2"]))
    for sem in range(1, 9):
        story.append(Paragraph(f"<b>Semester {sem}</b>", styles["Heading3"]))
        courses = semesters.get(sem, [])
        if not courses:
            story.append(Paragraph("No courses entered.", styles["Normal"]))
            story.append(Spacer(1, 8))
            continue

        crows = [["Course", "Credits", "Grade", "Grade Point", "QP (GP×Credits)"]]
        for c in courses:
            crows.append([
                c.name or "-",
                f"{c.credits:.2f}",
                c.grade or "-",
                f"{c.gp:.2f}",
                f"{(c.gp * c.credits):.2f}",
            ])

        ct = Table(crows, hAlign="LEFT", colWidths=[210, 60, 55, 70, 85])
        ct.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
            ("PADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(ct)
        story.append(Spacer(1, 10))

    doc.build(story)
    pdf = buf.getvalue()
    buf.close()
    return pdf
