# export_utils.py

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from docx import Document


def export_pdf(content: str, filename="lecture_notes.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    for line in content.split("\n"):
        story.append(Paragraph(line, styles["Normal"]))

    doc.build(story)
    return filename


def export_docx(content: str, filename="lecture_notes.docx"):
    doc = Document()
    doc.add_heading("Lecture Notes", level=1)

    for line in content.split("\n"):
        doc.add_paragraph(line)

    doc.save(filename)
    return filename
