"""
Retriever for tender documents
Supports:
- Semantic retrieval
- Dynamic query decomposition (broad questions)
- Deduplication across clauses/pages
"""

import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from query_planner import decompose_question   # ✅ NEW

DB_PATH = "vector_db"


class TenderRetriever:
    def __init__(self, top_k: int = 6):
        self.top_k = top_k

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vectorstore = FAISS.load_local(
            DB_PATH,
            self.embeddings,
            allow_dangerous_deserialization=True
        )

    # -----------------------------
    # Basic semantic retrieval
    # -----------------------------
    def retrieve(self, query: str):
        docs = self.vectorstore.similarity_search(
            query,
            k=self.top_k
        )
        return docs

    # -----------------------------
    # Context builder (unchanged)
    # -----------------------------
    def build_context(self, docs):
        context_blocks = []
        seen = set()

        for doc in docs:
            clause = doc.metadata.get("clause", "Not mentioned")
            page = doc.metadata.get("page", "Not mentioned")
            source = doc.metadata.get("source", "Unknown")

            key = (clause, page, doc.page_content[:120])
            if key in seen:
                continue
            seen.add(key)

            block = (
                f"[Source: {source} | Clause: {clause} | Page: {page}]\n"
                f"{doc.page_content}"
            )

            context_blocks.append(block)

        return "\n\n".join(context_blocks)

    # -----------------------------
    # NEW: Dynamic multi-query retrieval
    # -----------------------------
    def retrieve_dynamic(self, question: str):
        """
        Uses query decomposition for broad questions
        """
        sub_queries = decompose_question(question)

        all_docs = []

        for q in sub_queries:
            docs = self.retrieve(q)
            all_docs.extend(docs)

        # Deduplicate across sub-queries
        unique = {}
        for d in all_docs:
            key = (
                d.metadata.get("clause"),
                d.metadata.get("page"),
                d.page_content[:200]
            )
            unique[key] = d

        return list(unique.values())

    # -----------------------------
    # NEW: Smart entry point
    # -----------------------------
    def retrieve_with_context_smart(self, question: str):
        """
        Auto-selects retrieval strategy
        """
        docs = self.retrieve_dynamic(question)
        context = self.build_context(docs)
        return context, docs

    # -----------------------------
    # Backward compatibility
    # -----------------------------
    def retrieve_with_context(self, query: str):
        docs = self.retrieve(query)
        context = self.build_context(docs)
        return context, docs
