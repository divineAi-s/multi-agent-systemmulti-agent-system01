import json
from statistics import mean
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

def calculator(nums_a, nums_b=None):
    """Return stats for one or two numeric lists."""
    def stats(xs):
        return {
            "count": len(xs),
            "min": min(xs) if xs else None,
            "max": max(xs) if xs else None,
            "avg": sum(xs)/len(xs) if xs else None
        }
    result = {"a": stats(nums_a)}
    if nums_b is not None:
        result["b"] = stats(nums_b)
        result["delta_avg"] = result["a"]["avg"] - result["b"]["avg"]
    return result

def faq_lookup(question: str):
    faq_path = DATA_DIR / "faq.json"
    if not faq_path.exists():
        return "FAQ database not found."
    faq = json.loads(faq_path.read_text())
    q = question.lower().strip("?!. ")
    for entry in faq:
        if any(token in q for token in entry.get("keywords", [])):
            return entry.get("answer")
    return "I couldn't find an FAQ entry for that yet."

def save_report(content: str, filename: str = "report.txt"):
    out = Path(filename)
    out.write_text(content)
    return str(out.resolve())
