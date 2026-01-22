# Simple, explicit conversation memory (LangChain 1.x friendly)

from collections import defaultdict

memory_store = defaultdict(list)

def add_turn(session_id: str, question: str, answer: str, limit: int = 5):
    memory_store[session_id].append({
        "question": question,
        "answer": answer
    })
    # keep last N turns
    memory_store[session_id] = memory_store[session_id][-limit:]


def get_memory(session_id: str):
    history = memory_store.get(session_id, [])
    if not history:
        return ""

    blocks = []
    for i, turn in enumerate(history, 1):
        blocks.append(
            f"Previous Q{i}: {turn['question']}\n"
            f"Previous A{i}: {turn['answer']}"
        )
    return "\n\n".join(blocks)
