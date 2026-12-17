"""Replace the local adapter with your Week 7 RAG retrieval function."""
DESCRIPTION = "Search approved internal knowledge-base content and return relevant passages."
JSON_SCHEMA = {"type":"object","properties":{"question":{"type":"string","minLength":1}},
               "required":["question"],"additionalProperties":False}
RISK = "low (read-only)"
DOCUMENTS = [
    {"text": "Annual leave policy: employees should submit leave requests through the HR portal.", "source": "leave_policy.md"},
    {"text": "Sales reporting: regional totals are calculated from completed sales records.", "source": "sales_guide.md"},
]

def search_knowledge_base(question: str):
    if not question.strip():
        raise ValueError("question cannot be empty")
    # Demo lexical retrieval; connect your Week 7 vector/BM25/RRF pipeline here.
    terms = set(question.lower().split())
    ranked = sorted(DOCUMENTS, key=lambda d: sum(t in d["text"].lower() for t in terms), reverse=True)
    return [{"text": d["text"], "source": d["source"]} for d in ranked[:3]]
