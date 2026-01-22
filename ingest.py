# '''Document ingestion'''

# import os
# import pdfplumber
# from docx import Document

# from chunker import clause_chunks
# from langchain_community.embeddings import HuggingFaceEmbeddings
# from langchain_community.vectorstores import FAISS

# DB_PATH = "vector_db"
# os.makedirs(DB_PATH, exist_ok=True)


# def extract_text(file_path: str) -> str:
#     if file_path.endswith(".pdf"):
#         with pdfplumber.open(file_path) as pdf:
#             text = "\n".join(
#                 page.extract_text() or "" for page in pdf.pages
#             )

#     elif file_path.endswith(".docx"):
#         doc = Document(file_path)
#         text = "\n".join(para.text for para in doc.paragraphs)

#     else:
#         raise ValueError("Unsupported file format")

#     return text.strip()


# def ingest_document(file_path: str, metadata: dict | None = None):
#     # 1️⃣ Extract text
#     text = extract_text(file_path)
#     if not text:
#         raise ValueError("No text extracted")

#     # 2️⃣ Clause-aware chunking
#     chunks = clause_chunks(text)
#     if not chunks:
#         raise ValueError("No chunks created")

#     # 3️⃣ Embeddings
#     embeddings = HuggingFaceEmbeddings(
#         model_name="sentence-transformers/all-MiniLM-L6-v2"
#     )

#     index_path = os.path.join(DB_PATH, "index.faiss")

#     # 4️⃣ Create or update FAISS
#     if os.path.exists(index_path):
#         vectorstore = FAISS.load_local(
#             DB_PATH,
#             embeddings,
#             allow_dangerous_deserialization=True
#         )
#         vectorstore.add_texts(
#             chunks,
#             metadatas=[metadata] * len(chunks) if metadata else None
#         )
#     else:
#         vectorstore = FAISS.from_texts(
#             chunks,
#             embeddings,
#             metadatas=[metadata] * len(chunks) if metadata else None
#         )

#     vectorstore.save_local(DB_PATH)


# # ## Initial Ingestion only
# # ingest_document(
# #     r"data\raw\TENDER NO. CQI8171P25.pdf",
# #     metadata={"source": "Bhubaneswar Tender.pdf"}
# # )


'''Document ingestion with clause & page awareness'''

import os
import pdfplumber
from docx import Document

from chunker import clause_chunks
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

DB_PATH = "vector_db"
os.makedirs(DB_PATH, exist_ok=True)


def extract_pages(file_path: str):
    """Extract text page-wise with page numbers"""
    pages = []

    if file_path.endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            for page_no, page in enumerate(pdf.pages, start=1):
                text = page.extract_text()
                if text:
                    pages.append({
                        "page": page_no,
                        "text": text.strip()
                    })

    elif file_path.endswith(".docx"):
        doc = Document(file_path)
        full_text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
        pages.append({
            "page": 1,
            "text": full_text
        })

    else:
        raise ValueError("Unsupported file format")

    return pages


def ingest_document(file_path: str, source_name: str):
    # 1️⃣ Extract page-wise text
    pages = extract_pages(file_path)
    if not pages:
        raise ValueError("No text extracted")

    enriched_chunks = []

    # 2️⃣ Clause-aware chunking per page
    for page in pages:
        page_no = page["page"]
        page_text = page["text"]

        chunks = clause_chunks(page_text)

        for chunk in chunks:
            clause_no = extract_clause_number(chunk)

            enriched_text = (
                f"[Clause: {clause_no or 'Not mentioned'} | Page: {page_no}]\n"
                f"{chunk}"
            )

            enriched_chunks.append({
                "text": enriched_text,
                "metadata": {
                    "source": source_name,
                    "page": page_no,
                    "clause": clause_no
                }
            })

    if not enriched_chunks:
        raise ValueError("No chunks created")

    texts = [c["text"] for c in enriched_chunks]
    metadatas = [c["metadata"] for c in enriched_chunks]

    # 3️⃣ Embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    index_path = os.path.join(DB_PATH, "index.faiss")

    # 4️⃣ Create or update FAISS
    if os.path.exists(index_path):
        vectorstore = FAISS.load_local(
            DB_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )
        vectorstore.add_texts(texts, metadatas=metadatas)
    else:
        vectorstore = FAISS.from_texts(texts, embeddings, metadatas=metadatas)

    vectorstore.save_local(DB_PATH)


def extract_clause_number(text: str):
    import re

    # Match clause numbers like:
    # 5
    # 5.1
    # 5.16.2
    # at the beginning of a line
    match = re.search(
        r'^\s*(\d+(?:\.\d+){0,3})\s+[A-Z]',
        text,
        re.MULTILINE
    )

    return match.group(1) if match else None

if __name__ == "__main__":
    # Initial Tender ingestion (run once manually)
    ingest_document(
        r"data\raw\TENDER NO. CQI8171P25.pdf",
        source_name="Bhubaneswar Tender.pdf"
    )

