import pdfplumber
import PyPDF2
from docx import Document

def extract_text(uploaded_file) -> str | None:
    if not uploaded_file:
        return None
    
    ext = uploaded_file.name.split('.')[-1].lower()
    
    if ext == "pdf":
        return _extract_pdf(uploaded_file)
    elif ext == "docx":
        return _extract_docx(uploaded_file)
    return None

def _extract_pdf(file_obj) -> str | None:
    text = ""
    try:
        with pdfplumber.open(file_obj) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception:
        file_obj.seek(0)
        try:
            pdf_reader = PyPDF2.PdfReader(file_obj)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        except Exception as e:
            return None
    return text.strip() if text.strip() else None

def _extract_docx(file_obj) -> str | None:
    try:
        doc = Document(file_obj)
        return "\n".join([p.text for p in doc.paragraphs]).strip()
    except Exception as e:
        return None