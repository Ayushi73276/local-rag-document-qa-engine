# 📚 Local RAG Document Q&A & Citation Search Engine

A modular, **100% Offline Retrieval-Augmented Generation (RAG)** knowledge assistant built with **Python**, **Scikit-Learn**, **PyPDF**, and **Streamlit**. Designed for privacy-sensitive enterprise workflows, the engine parses multi-page PDF and text documents into overlapping semantic chunks, builds a sublinear **TF-IDF (1–2 n-gram) vector index**, and answers natural-language queries with verifiable source citations and relevance scores—requiring zero external LLM API keys.

---

## ✨ Key Capabilities
- **Multi-Format Document Ingestion:** Parses uploaded `.pdf`, `.txt`, and `.md` files (or built-in corporate policy documents) into sentence-level overlapping chunks (`src/chunker.py`).
- **Vector Similarity Retrieval & Grounding:** Ranks passages via **Cosine Similarity** over n-gram TF-IDF matrices and extracts the highest-overlap answer sentence (`src/retriever.py`) to eliminate hallucination.
- **Verifiable Citation Trail:** Displays exact document filenames, chunk IDs (`Document.pdf#C1`), and relevance confidence percentages alongside expandable source passages.

---

## 📂 Project Architecture

```text
local-rag-document-qa-engine/
├── data/
│   ├── __init__.py             # Data package initializer
│   └── sample_knowledge.py     # Built-in enterprise security, SLA & HR policy corpus
├── src/
│   ├── __init__.py             # Core RAG package initializer
│   ├── chunker.py              # PDF/TXT text extractor & overlapping sentence chunker
│   └── retriever.py            # TF-IDF vector indexer & Cosine Similarity RAG engine
├── tests/
│   └── test_rag.py             # Automated pytest unit tests for chunking & retrieval
├── app.py                      # Interactive Streamlit RAG Q&A & Citation Studio
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
