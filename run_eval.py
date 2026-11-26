import json
import time
from pathlib import Path
import requests

WEBHOOK_URL = "http://localhost:5678/webhook/d67a3760-92a4-46c5-95cf-45eaff36e578"
EVAL_FILE = Path("eval/test_messages.json")
RESULTS_FILE = Path("eval/eval_results.json")


def normalize_items(items):
    if not isinstance(items, list):
        return []
    normalized = []
    for item in items:
        if isinstance(item, dict):
            name = str(item.get("name", "")).strip().lower()
            qty = int(item.get("quantity", 1) or 1)
            if name:
                normalized.append((name, qty))
    return sorted(normalized)


def main():
    test_cases = json.loads(EVAL_FILE.read_text(encoding="utf-8"))
    results = []

    print(f"Running {len(test_cases)} evaluation messages against {WEBHOOK_URL}...\n")

    for case in test_cases:
        payload = {"name": case["name"], "message": case["message"]}
        try:
            resp = requests.post(WEBHOOK_URL, json=payload, timeout=30)
            resp.raise_for_status()
            raw = resp.json()
            actual = raw.get("output", raw) if isinstance(raw, dict) else {}
        except Exception as exc:
            actual = {"error": str(exc)}

        expected_cat = case["expected"]["category"].strip().lower()
        actual_cat = str(actual.get("category", "")).strip().lower()

        expected_items = normalize_items(case["expected"]["items"])
        actual_items = normalize_items(actual.get("items", []))

        cat_match = expected_cat == actual_cat
        items_match = expected_items == actual_items
        passed = cat_match and items_match
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] Case #{case['id']} ({case['edge_case']}) -> expected={expected_cat}, actual={actual_cat}")

        results.append({
            "id": case["id"],
            "edge_case": case["edge_case"],
            "expected": case["expected"],
            "actual": actual,
            "category_match": cat_match,
            "items_match": items_match,
            "passed": passed
        })
        time.sleep(3.0)

    RESULTS_FILE.write_text(json.dumps(results, indent=2), encoding="utf-8")
    passed_count = sum(1 for r in results if r["passed"])
    cat_count = sum(1 for r in results if r["category_match"])
    print(f"\nCategory Accuracy: {cat_count}/{len(results)} ({(cat_count / len(results)) * 100:.1f}%)")
    print(f"Strict Exact Match: {passed_count}/{len(results)} ({(passed_count / len(results)) * 100:.1f}%)")
    print(f"Saved detailed results to {RESULTS_FILE}")


if __name__ == "__main__":
    main()
