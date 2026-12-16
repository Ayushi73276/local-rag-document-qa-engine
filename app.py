import streamlit as st
import pandas as pd
from data.sample_knowledge import SAMPLE_DOCUMENTS
from src.chunker import extract_text_from_pdf, chunk_document
from src.retriever import LocalRAGEngine

st.set_page_config(page_title="Local RAG Document Q&A Engine", page_icon="📚", layout="wide")

st.title("📚 Local RAG Document Q&A & Citation Search Engine")
st.write("Offline **Retrieval-Augmented Generation (RAG)** knowledge assistant using **Overlapping Sentence Chunking**, **TF-IDF N-Gram Vector Indexing**, and **Cosine Similarity Grounded Citations**.")

# Sidebar Knowledge Base Controls
st.sidebar.header("🗂️ Knowledge Base Configuration")
kb_mode = st.sidebar.radio("Document Source:", ["Built-in Enterprise Policy Docs", "Upload Custom PDF / TXT Files"])
chunk_size = st.sidebar.slider("Sentences per Chunk:", min_value=2, max_value=6, value=3)
top_k = st.sidebar.slider("Top Citations to Retrieve:", min_value=1, max_value=5, value=3)

all_chunks = []
doc_count = 0

if kb_mode == "Built-in Enterprise Policy Docs":
    doc_count = len(SAMPLE_DOCUMENTS)
    for doc in SAMPLE_DOCUMENTS:
        all_chunks.extend(chunk_document(doc["text"], doc["source"], chunk_size=chunk_size, overlap=1))
else:
    uploaded_files = st.sidebar.file_uploader("Upload PDF or TXT files", type=["pdf", "txt", "md"], accept_multiple_files=True)
    if uploaded_files:
        doc_count = len(uploaded_files)
        for uf in uploaded_files:
            if uf.name.lower().endswith(".pdf"):
                raw_text = extract_text_from_pdf(uf)
            else:
                raw_text = uf.read().decode("utf-8", errors="ignore")
            all_chunks.extend(chunk_document(raw_text, uf.name, chunk_size=chunk_size, overlap=1))
    else:
        st.info("👈 Upload one or more **PDF / TXT** documents in the sidebar, or switch to **Built-in Enterprise Policy Docs**.")
        st.stop()

engine = LocalRAGEngine()
engine.index_chunks(all_chunks)

# KPI Metrics Bar
k1, k2, k3, k4 = st.columns(4)
k1.metric("Indexed Documents", doc_count)
k2.metric("Searchable Vector Chunks", len(all_chunks))
k3.metric("Retrieval Algorithm", "TF-IDF + Cosine")
k4.metric("API Dependency", "100% Offline")

st.divider()

# Question Input & Sample Prompts
if kb_mode == "Built-in Enterprise Policy Docs":
    sample_q = st.selectbox("Quick Sample Questions (or type your own below):", [
        "Custom Question...",
        "What is the API rate limit for Enterprise tier keys?",
        "How much daily meal and broadband reimbursement can employees claim?",
        "What VPN and MFA rules are required for remote database access?"
    ])
    default_q = "" if sample_q == "Custom Question..." else sample_q
else:
    default_q = ""

user_question = st.text_input("🔍 Ask a question grounded in your documents:", value=default_q, placeholder="e.g., What is the monthly API uptime SLA?")

if st.button("Search & Generate Grounded Answer 🚀", use_container_width=True):
    if user_question.strip():
        result = engine.query(user_question, top_k=top_k)

        if result["citations"]:
            st.subheader("💡 Grounded Answer")
            st.success(f"**{result['answer']}**")
            st.caption(f"Primary Source: `{result['top_source']}` | Semantic Match Score: **{result['confidence_pct']}%**")

            st.subheader("📑 Retrieved Source Citations")
            for idx, cit in enumerate(result["citations"], 1):
                with st.expander(f"Citation #{idx} — {cit['chunk_id']} ({cit['relevance_pct']}% Match)", expanded=(idx == 1)):
                    st.write(cit["passage"])
        else:
            st.warning(result["answer"])
    else:
        st.warning("Please enter a question first.")
        