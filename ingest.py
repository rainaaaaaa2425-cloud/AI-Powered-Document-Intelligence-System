"""
ingest.py
Handles unstructured data ingestion: pulls raw text out of
PDF, DOCX, TXT, and EML files so downstream agents can work on it.
"""

import os
import email
from email import policy
from pypdf import PdfReader
import docx


def extract_text(file_path: str) -> str:
    """Detect file type by extension and return extracted plain text."""
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return _extract_pdf(file_path)
    elif ext == ".docx":
        return _extract_docx(file_path)
    elif ext == ".eml":
        return _extract_eml(file_path)
    elif ext in (".txt", ".md"):
        return _extract_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")


def _extract_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text_parts = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(text_parts).strip()


def _extract_docx(file_path: str) -> str:
    document = docx.Document(file_path)
    return "\n".join(p.text for p in document.paragraphs).strip()


def _extract_eml(file_path: str) -> str:
    with open(file_path, "rb") as f:
        msg = email.message_from_binary_file(f, policy=policy.default)
    subject = msg.get("subject", "")
    sender = msg.get("from", "")
    body = msg.get_body(preferencelist=("plain", "html"))
    body_text = body.get_content() if body else ""
    return f"Subject: {subject}\nFrom: {sender}\n\n{body_text}".strip()


def _extract_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read().strip()


if __name__ == "__main__":
    # Quick manual test: python ingest.py sample_docs/somefile.pdf
    import sys
    if len(sys.argv) > 1:
        print(extract_text(sys.argv[1])[:500])
