import json
from pathlib import Path
from src.day4_rag_eval import retrieve, load_chunks

def test_current_policy_retrieval_excludes_archive():
    chunks = [
        {"text":"Archived policy says 8 casual leave days.","source":"old.txt","year":2022},
        {"text":"Current policy says 12 casual leave days.","source":"current.txt","year":2026}
    ]
    found = retrieve("How many casual leave days per year?", chunks)
    assert found and all(item["source"] != "old.txt" for item in found)

def test_unanswerable_question_returns_no_matches():
    chunks = [{"text":"Employees receive 12 casual leave days per year.","source":"leave.txt","year":2026}]
    assert retrieve("Which cryptocurrency exchange is approved for personal trading?", chunks) == []

def test_golden_dataset_has_25_records():
    records = [json.loads(line) for line in Path("golden.jsonl").read_text(encoding="utf-8").splitlines() if line]
    assert len(records) == 25
