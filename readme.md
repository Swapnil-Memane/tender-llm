📄 Tender & Contract Intelligence System using LLMs

📌 Overview
This project is an LLM-powered decision support system designed for tender evaluation, contract interpretation, and compliance checks in regulated industries such as Oil & Gas, EPC, and PSU projects.
Unlike generic chatbots, the system provides clause-grounded, auditable responses by combining:
Organization-specific tender documents
Statutory standards (e.g., IS codes)
Retrieval-Augmented Generation (RAG)

🎯 Problem Statement
In large infrastructure projects:
Tender documents run into hundreds of pages
Decisions must strictly adhere to contract clauses and statutory standards
Generic LLMs (e.g., ChatGPT) cannot:
Retain project-specific documents persistently
Provide clause traceability
Guarantee compliance or auditability
This leads to manual delays, inconsistent interpretations, and compliance risks.

💡 Solution
A controlled LLM orchestration system that:
Ingests tender & contract documents
Allows incremental document uploads (addendums, amendments)
Retrieves only relevant clauses using vector search

Generates:
Contractual decisions
Approval / clarification emails
Lists of missing information
Separates contractual and statutory knowledge sources

🏗️ System Architecture
User Query
   ↓
Retriever (FAISS Vector DB)
   ↓
Relevant Clauses / Standards
   ↓
Prompt Orchestration
   ↓
LLM (GPT-4o-mini)
   ↓
• Clause-based Answer
• Draft Email
• Missing Info Checklist

🧠 Key Design Decisions
1️⃣ Retrieval-Augmented Generation (RAG)
Prevents hallucinations
Ensures responses are grounded in uploaded documents
Enables audit-ready decision support

2️⃣ Clause-Aware Chunking
Documents are split by contract clauses, not fixed token windows
Preserves legal and technical meaning

3️⃣ Incremental Knowledge Updates
New documents can be uploaded at any time
Vector database is updated without retraining the model

4️⃣ Source Separation
Tender / Contract documents stored separately
IS standards / statutory documents stored separately
Prevents logical mixing of contractual vs regulatory obligations

🔧 Technology Stack
Layer	Technology
Backend	Python, FastAPI
LLM	OpenAI GPT-4o-mini
Embeddings	text-embedding-3-small
Vector DB	FAISS (local)
Document Parsing	pdfplumber, python-docx
Deployment	CPU-only (16 GB RAM)

📂 Project Structure
tender-llm/
│
├── app.py                  # FastAPI entry point
├── ingest.py               # Document ingestion
├── chunker.py              # Clause-aware chunking
├── embeddings.py           # Embedding generation
├── retriever.py            # Semantic search
├── prompts.py              # Prompt templates
├── llm.py                  # LLM wrapper
│
├── data/
│   ├── raw_docs/
│   └── processed_chunks/
│
├── vector_db/
├── requirements.txt
└── README.md

🧪 Example Use Cases
🔹 Contractual Decision
Question:
Can piling works proceed before completion of soil compaction?
System Output:
Extracted relevant clauses
Clause-based recommendation
Explicit list of missing approvals (if any)

🔹 Email Drafting
Automatically generates:
Approval letters
Clarification emails
Contractor compliance notices
Tone: Formal / Contractual

🔹 Missing Information Detection
The system explicitly highlights:
Missing drawings
Pending test reports
Required statutory approvals

💰 API Cost Estimation
One-time Document Ingestion
~1 million tokens → ~$0.02 (₹2)
Per Query Cost
Average cost per query: ~₹0.04
Monthly cost (10 users, 20 queries/day): ₹200–300
Cost control achieved via:
Clause-aware chunking
Top-K retrieval
Context length limits
Deterministic outputs

🖥️ System Requirements
CPU-only system
16 GB RAM
No GPU required
Tested on AMD Ryzen 5 (7000 series)

🚀 Future Enhancements
Role-based access control
Local LLM (LLaMA) integration
Citation highlighting in UI
Versioned document tracking
Integration with SAP PM / DMS


👤 Author

Swapnil Memane
Senior Engineer – CBG Projects (Oil & Gas)
AI/ML | NLP | LLM Systems | RAG Architectures