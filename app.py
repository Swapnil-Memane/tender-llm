# '''Fast API Entry Point'''

# from fastapi import FastAPI
# from embeddings import load_vectorstore
# from retriever import retrieve_context
# from prompts import DECISION_PROMPT
# from llm import call_llm

# app = FastAPI()

# vectorstore = load_vectorstore()

# # @app.post("/ask")
# # def ask(question: str):
# #     context = retrieve_context(question, vectorstore)
# #     prompt = DECISION_PROMPT.format(context=context, question=question)
# #     answer = call_llm(prompt)
# #     return {"answer": answer}


# @app.post("/ask")
# def ask(question: str):
#     try:
#         context = retrieve_context(question, vectorstore)
#         prompt = DECISION_PROMPT.format(context=context, question=question)
#         answer = call_llm(prompt)
#         return {"answer": answer}
#     except Exception as e:
#         import traceback
#         print(traceback.format_exc())
#         return {"error": str(e)}


# '''FastAPI Entry Point for Tender Q&A'''

# from fastapi import FastAPI
# from pydantic import BaseModel

# from embeddings import load_vectorstore
# from retriever import TenderRetriever
# from prompts import DECISION_PROMPT
# from llm import call_llm

# app = FastAPI(title="Tender Intelligence API")


# class QuestionRequest(BaseModel):
#     question: str


# # Initialise retriever once (startup)
# retriever = TenderRetriever(top_k=20)


# @app.post("/ask")
# def ask(request: QuestionRequest):
#     """
#     Ask a question against tender documents.
#     Ensures multi-clause, multi-page aggregation.
#     """
#     try:
#         # 1️⃣ Retrieve aggregated context + docs
#         context, docs = retriever.retrieve_with_context(
#             request.question
#         )

#         if not context.strip():
#             return {"answer": "Not found in document"}

#         # 2️⃣ Build strict, citation-aware prompt
#         prompt = DECISION_PROMPT.format(
#             context=context,
#             question=request.question
#         )

#         # 3️⃣ Call LLM
#         answer = call_llm(prompt)

#         return {"answer": answer}

#     except Exception as e:
#         import traceback
#         traceback.print_exc()
#         return {
#             "error": "Internal server error",
#             "details": str(e)
#         }

# '''FastAPI Entry Point for Tender Q&A'''

# from fastapi import FastAPI
# from pydantic import BaseModel

# from embeddings import load_vectorstore
# from retriever import TenderRetriever
# from prompts import DECISION_PROMPT
# from llm import call_llm

# app = FastAPI(title="Tender Intelligence API")


# class QuestionRequest(BaseModel):
#     question: str


# # Initialise retriever once (startup)
# retriever = TenderRetriever(top_k=20)


# @app.post("/ask")
# def ask(request: QuestionRequest):
#     """
#     Ask a question against tender documents.
#     Ensures multi-clause, multi-page aggregation.
#     """
#     try:
#         # 1️⃣ Retrieve aggregated context + docs
#         context, docs = retriever.retrieve_with_context(
#             request.question
#         )

#         if not context.strip():
#             return {"answer": "Not found in document"}

#         # 2️⃣ Build strict, citation-aware prompt
#         prompt = DECISION_PROMPT.format(
#             context=context,
#             question=request.question
#         )

#         # 3️⃣ Call LLM
#         answer = call_llm(prompt)

#         return {"answer": answer}

#     except Exception as e:
#         import traceback
#         traceback.print_exc()
#         return {
#             "error": "Internal server error",
#             "details": str(e)
#         }
    
## Incremental RAG app (LangChain 1.x compatible)

from fastapi import FastAPI
from pydantic import BaseModel
import uuid

from retriever import TenderRetriever
from prompts import DECISION_PROMPT
from llm import call_llm
from memory import get_memory, add_turn

app = FastAPI(title="Tender Intelligence API")

retriever = TenderRetriever(top_k=20)


class AskRequest(BaseModel):
    question: str
    session_id: str | None = None


@app.post("/ask")
def ask(request: AskRequest):
    try:
        # 1️⃣ Session handling
        session_id = request.session_id or str(uuid.uuid4())

        # 2️⃣ Retrieve tender context (authoritative)
        tender_context, _ = retriever.retrieve_with_context_smart(
            request.question
        )

        if not tender_context.strip():
            return {
                "session_id": session_id,
                "answer": "Not found in document"
            }

        # 3️⃣ Retrieve previous conversation memory (supporting)
        memory_context = get_memory(session_id)

        # 4️⃣ Build prompt (tender > memory)
        prompt = DECISION_PROMPT.format(
            tender_context=tender_context,
            memory_context=memory_context,
            question=request.question
        )

        # 5️⃣ Call LLM
        answer = call_llm(prompt)

        # 6️⃣ Save this turn for incremental answers
        add_turn(session_id, request.question, answer)

        return {
            "session_id": session_id,
            "answer": answer
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": str(e)}
