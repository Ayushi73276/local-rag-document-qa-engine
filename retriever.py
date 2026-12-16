import re
from typing import List, Dict
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class LocalRAGEngine:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
        self.chunks: List[Dict] = []
        self.tfidf_matrix = None

    def index_chunks(self, chunks: List[Dict]) -> None:
        """Builds a vector search index over all document chunks."""
        self.chunks = chunks
        if not chunks:
            self.tfidf_matrix = None
            return
        corpus = [c["text"] for c in chunks]
        self.tfidf_matrix = self.vectorizer.fit_transform(corpus)

    def query(self, question: str, top_k: int = 3) -> Dict:
        """Retrieves top-k relevant chunks and synthesizes a cited answer."""
        if not self.chunks or self.tfidf_matrix is None or not question.strip():
            return {"answer": "No indexed documents available.", "citations": []}

        q_vec = self.vectorizer.transform([question])
        scores = cosine_similarity(q_vec, self.tfidf_matrix).flatten()
        ranked_indices = np.argsort(scores)[::-1][:top_k]

        citations = []
        for idx in ranked_indices:
            score_pct = round(float(scores[idx]) * 100, 1)
            if score_pct > 2.0:
                citations.append({
                    "chunk_id": self.chunks[idx]["chunk_id"],
                    "source": self.chunks[idx]["source"],
                    "relevance_pct": score_pct,
                    "passage": self.chunks[idx]["text"]
                })

        if not citations:
            return {
                "answer": "No strongly matching passage found in the indexed documents. Try rephrasing with specific keywords.",
                "citations": []
            }

        # Extract the highest-matching sentence inside top chunk for a crisp direct answer
        best_passage = citations[0]["passage"]
        q_tokens = set(re.findall(r"\w+", question.lower()))
        candidate_sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", best_passage) if s.strip()]
        best_sentence = max(
            candidate_sentences,
            key=lambda s: len(q_tokens.intersection(set(re.findall(r"\w+", s.lower()))))
        )

        return {
            "answer": best_sentence,
            "top_source": citations[0]["source"],
            "confidence_pct": citations[0]["relevance_pct"],
            "citations": citations
        }
    