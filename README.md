# Brew & Bean - AI Cost Monitoring & Evaluation Pipeline

Automated n8n customer triage workflow with real-time token usage and USD cost logging to CSV, paired with a 10-case edge-case evaluation harness and Pandas cost reporting script.

## Evaluation Success Rate Definition
Success Rate is defined strictly as an end-to-end exact match on both triage category and normalized item names/quantities (40.0%, or 4/10), because natural phrasing variations, word-based quantities, and spelling typos in customer messages cause exact string mismatches even when intent routing succeeds.

## Repository Structure
- `workflow.json` - Exported n8n workflow (Webhook -> AI Agent -> category routing + token cost CSV logger)
- `usage_logs.csv` - Logged request metrics (`timestamp`, `tokens_used`, `cost`)
- `eval/test_messages.json` - 10 tricky customer messages covering slang, mixed orders, complaints, and menu inquiries
- `eval/eval_results.json` - Structured evaluation output comparing expected vs. actual classifications
- `run_eval.py` - Automated webhook evaluation runner
- `cost_report.py` - Pandas script calculating total cost, average cost per request, projected cost per 100 requests, and strict success rate

## How to Run
1. Install dependencies: `pip install requests pandas`
2. Run evaluation against n8n webhook: `python run_eval.py`
3. Generate cost & accuracy summary: `python cost_report.py`
