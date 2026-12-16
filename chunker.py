import re
from typing import List, Dict
from pypdf import PdfReader


def extract_text_from_pdf(file_obj) -> str:
    """Extracts plain text across all pages of an uploaded PDF file."""
    reader = PdfReader(file_obj)
    pages_text = []
    for page in reader.pages:
        content = page.extract_text() or ""
        pages_text.append(content.strip())
    return "\n".join(pages_text)


def chunk_document(text: str, source_name: str, chunk_size: int = 3, overlap: int = 1) -> List[Dict]:
    """Splits document text into overlapping sentence chunks with source metadata."""
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []

    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", cleaned) if len(s.strip()) > 10]
    if not sentences:
        return [{"chunk_id": f"{source_name}#1", "source": source_name, "text": cleaned}]

    chunks = []
    step = max(1, chunk_size - overlap)
    for idx in range(0, len(sentences), step):
        window = sentences[idx: idx + chunk_size]
        chunk_text = " ".join(window)
        chunks.append({
            "chunk_id": f"{source_name}#C{len(chunks) + 1}",
            "source": source_name,
            "text": chunk_text
        })
        if idx + chunk_size >= len(sentences):
            break

    return chunks
