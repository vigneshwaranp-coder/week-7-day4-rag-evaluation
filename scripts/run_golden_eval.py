import json, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from src.day4_rag_eval import run_eval
rows=run_eval(root/"golden.jsonl",root/"chunks.jsonl",root/"golden_eval_rerun.jsonl")
summary=json.loads((root/"manual_faithfulness_summary.json").read_text(encoding="utf-8"))
score=float(summary["manual_faithfulness"])
print("Golden questions evaluated:",len(rows))
print("Manual faithfulness:",round(score,3))
if len(rows)!=25: raise SystemExit("FAIL: expected 25 golden questions")
if score<0.80: raise SystemExit("FAIL: manual faithfulness is below 0.80")
print("PASS: golden evaluation and faithfulness quality gate")
