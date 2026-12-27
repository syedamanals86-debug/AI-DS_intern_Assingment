"""25-question test. Run: python evaluate25.py before   (query rewriting OFF)
                    python evaluate25.py after    (query rewriting ON)"""
import csv
import sys

import rag_core

if len(sys.argv) != 2 or sys.argv[1] not in ("before", "after"):
    sys.exit("Use: python evaluate25.py before   or   python evaluate25.py after")
stage = sys.argv[1]
rag_core.USE_REWRITE = stage == "after"  # the one change being tested

with open("eval/questions.csv", encoding="utf-8-sig") as f:
    questions = list(csv.DictReader(f))
if len(questions) != 25 or any(not q["question"].strip() for q in questions):
    sys.exit("Fill in all 25 questions in eval/questions.csv first.")

print("Model:", rag_core.MODEL_NAME, "| query rewriting:", rag_core.USE_REWRITE)
rag_core.ask("warm up")  # load the model so the first timing is fair
rows = []
for q in questions:
    result = rag_core.ask(q["question"])
    pages = [s["page"] for s in result["sources"]]
    gold = [int(x) for x in q["gold_page"].split(";") if x.strip().isdigit()]
    rows.append({**q,
                 "answer": result["answer"],
                 "pages_used": " ".join(map(str, pages)),
                 "seconds": result["seconds"],
                 "right_page_found": int(any(g in pages for g in gold)) if gold else "",
                 "correct": "", "made_up": ""})
    print(q["id"], f"{result['seconds']}s", result["answer"][:70].replace("\n", " "))

memory = round(sum(m["size"] for m in rag_core.llm.ps()["models"]) / 1e9, 2)
for row in rows:
    row["model"], row["model_memory_gb"] = rag_core.MODEL_NAME, memory

out = f"eval/results_{stage}.csv"
with open(out, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print(f"Saved {out}. Now type 1 or 0 in the 'correct' and 'made_up' columns.")
