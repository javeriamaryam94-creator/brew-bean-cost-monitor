import json
from pathlib import Path
import pandas as pd

CSV_FILE = Path("usage_logs.csv")
RESULTS_FILE = Path("eval/eval_results.json")

def main():
    if not CSV_FILE.exists():
        raise FileNotFoundError("usage_logs.csv not found. Run run_eval.py first.")

    df = pd.read_csv(CSV_FILE)
    df["tokens_used"] = pd.to_numeric(df["tokens_used"], errors="coerce").fillna(0)
    df["cost"] = pd.to_numeric(df["cost"], errors="coerce").fillna(0.0)

    total_requests = len(df)
    total_tokens = int(df["tokens_used"].sum())
    avg_tokens = df["tokens_used"].mean() if total_requests else 0.0
    total_cost = df["cost"].sum()
    avg_cost = df["cost"].mean() if total_requests else 0.0
    cost_per_100 = avg_cost * 100

    passed_count = 0
    intent_count = 0
    total_eval = 0
    if RESULTS_FILE.exists():
        results = json.loads(RESULTS_FILE.read_text(encoding="utf-8"))
        total_eval = len(results)
        passed_count = sum(1 for r in results if r.get("passed"))
        intent_count = sum(1 for r in results if r.get("category_match"))

    success_rate = (passed_count / total_eval * 100) if total_eval else 0.0
    intent_acc = (intent_count / total_eval * 100) if total_eval else 0.0

    print("=" * 52)
    print("  BREW & BEAN AI COST & EVALUATION REPORT")
    print("=" * 52)
    print(f"Total Logged Requests        : {total_requests}")
    print(f"Total Tokens Used            : {total_tokens:,}")
    print(f"Average Tokens / Request     : {avg_tokens:.1f}")
    print(f"Total Cost (USD)             : ${total_cost:.6f}")
    print(f"Average Cost / Request       : ${avg_cost:.6f}")
    print(f"Projected Cost / 100 Requests: ${cost_per_100:.6f}")
    print("-" * 52)
    print(f"Success Rate (Strict Match)  : {success_rate:.1f}% ({passed_count}/{total_eval})")
    print(f"Secondary Metric - Intent    : {intent_acc:.1f}% ({intent_count}/{total_eval})")
    print("=" * 52)

if __name__ == "__main__":
    main()
