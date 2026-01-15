# def retrieve_context(query, vectorstore, k=20):
#     docs = vectorstore.similarity_search(query, k=k)
#     return "\n\n".join([d.page_content for d in docs])

"""
Retriever for tender documents
Ensures scattered information is retrieved from multiple clauses/pages
"""

import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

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

    def retrieve(self, query: str):
        """
        Retrieve top-k relevant chunks (not just one),
        ensuring scattered tender info is captured
        """
        docs = self.vectorstore.similarity_search(
            query,
            k=self.top_k
        )

        return docs

    def build_context(self, docs):
        """
        Build LLM-visible context with clause & page info
        """
        context_blocks = []

        seen = set()  # to avoid duplicate chunks

        for doc in docs:
            clause = doc.metadata.get("clause", "Not mentioned")
            page = doc.metadata.get("page", "Not mentioned")
            source = doc.metadata.get("source", "Unknown")

            key = (clause, page, doc.page_content[:100])
            if key in seen:
                continue
            seen.add(key)

            block = (
                f"[Source: {source} | Clause: {clause} | Page: {page}]\n"
                f"{doc.page_content}"
            )

            context_blocks.append(block)

        return "\n\n".join(context_blocks)

    def retrieve_with_context(self, query: str):
        """
        One-call helper used by QA pipeline
        """
        docs = self.retrieve(query)
        context = self.build_context(docs)
        return context, docs
