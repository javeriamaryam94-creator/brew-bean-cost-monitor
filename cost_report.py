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

    cat_acc = 0.0
    strict_acc = 0.0
    if RESULTS_FILE.exists():
        results = json.loads(RESULTS_FILE.read_text(encoding="utf-8"))
        if results:
            cat_acc = sum(1 for r in results if r.get("category_match")) / len(results) * 100
            strict_acc = sum(1 for r in results if r.get("passed")) / len(results) * 100

    print("=" * 48)
    print("  BREW & BEAN AI COST & EVALUATION REPORT")
    print("=" * 48)
    print(f"Total Logged Requests   : {total_requests}")
    print(f"Total Tokens Used       : {total_tokens:,}")
    print(f"Average Tokens / Req    : {avg_tokens:.1f}")
    print(f"Total Cost (USD)        : ${total_cost:.6f}")
    print(f"Average Cost / Request  : ${avg_cost:.6f}")
    print(f"Projected Cost / 100 Req: ${cost_per_100:.6f}")
    print("-" * 48)
    print(f"Category Accuracy       : {cat_acc:.1f}%")
    print(f"Strict Item Exact Match : {strict_acc:.1f}%")
    print("=" * 48)

if __name__ == "__main__":
    main()
