"""
Dynamic query decomposition for tender questions
"""

from llm import call_llm


DECOMPOSE_PROMPT = """
Extract key sub-topics from the tender-related question below.
Return a comma-separated list of short search phrases.
Do NOT explain anything.

Question:
{question}
"""


def decompose_question(question: str) -> list[str]:
    response = call_llm(
        DECOMPOSE_PROMPT.format(question=question)
    )

    topics = [
        t.strip()
        for t in response.split(",")
        if len(t.strip()) > 3
    ]

    # Always include original question
    if question not in topics:
        topics.insert(0, question)

    # Deduplicate
    return list(dict.fromkeys(topics))
