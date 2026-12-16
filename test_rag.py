import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from data.sample_knowledge import SAMPLE_DOCUMENTS
from src.chunker import chunk_document
from src.retriever import LocalRAGEngine


def test_rag_chunking_and_retrieval():
    all_chunks = []
    for doc in SAMPLE_DOCUMENTS:
        all_chunks.extend(chunk_document(doc["text"], doc["source"], chunk_size=2, overlap=1))

    assert len(all_chunks) >= 3

    engine = LocalRAGEngine()
    engine.index_chunks(all_chunks)

    res = engine.query("What is the API rate limit for Enterprise tier keys?", top_k=2)
    assert "2,500" in res["answer"] or "Enterprise" in res["answer"]
    assert len(res["citations"]) >= 1
    assert res["citations"][0]["source"] == "Cloud_API_SLA_Architecture.pdf"
    