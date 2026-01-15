# import re

# def clause_chunks(text: str):
#     text = re.sub(r'\n+', '\n', text)

#     clauses = re.split(
#         r'(?=\n?\s*(?:Clause\s+)?\d+(?:\.\d+)*\s)',
#         text,
#         flags=re.IGNORECASE
#     )

#     return [c.strip() for c in clauses if len(c.strip()) > 300]


import re

def clause_chunks(text: str):
    """
    Split text into clause-based chunks.
    Ensures each chunk is meaningful and clause-aligned.
    """
    text = re.sub(r'\n+', '\n', text)

    clauses = re.split(
        r'(?=\n?\s*(?:Clause\s+)?\d+(?:\.\d+)*\s)',
        text,
        flags=re.IGNORECASE
    )

    return [
        c.strip()
        for c in clauses
        if len(c.strip()) > 250
    ]
