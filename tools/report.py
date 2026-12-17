DESCRIPTION = "Summarise supplied tool results into a concise business report."
JSON_SCHEMA = {"type":"object","properties":{"title":{"type":"string"},"results":{"type":"array","items":{}}},
               "required":["title","results"],"additionalProperties":False}
RISK = "low"

def generate_report(title: str, results: list):
    if not title.strip():
        raise ValueError("title cannot be empty")
    return {"title":title, "item_count":len(results),
            "summary":"; ".join(str(item) for item in results) if results else "No results returned."}
