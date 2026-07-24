# Ticket Triage Agent: Cost-Optimized AI Routing

An AI agent that classifies customer support tickets as **simple** or **complex**, using a tiered model-routing architecture to cut inference cost without sacrificing accuracy.

![Dashboard](dashboard_screenshot.png)

## Result

**40.4% reduction in inference cost, with zero accuracy loss**, by routing tickets through a cheap model first and escalating only the ones that genuinely needed deeper review.

| | Cost (18 tickets) | Accuracy |
|---|---|---|
| Baseline (every ticket → Claude Sonnet 4) | $0.0207 | 18/18 |
| Optimized (tiered routing) | $0.0123 | 18/18 |

Only 4 of 18 tickets (22%) required escalation to the strong model. The rest were correctly resolved by the cheap tier alone.

## How it works

**Baseline:** every ticket, regardless of complexity, is sent to Claude Sonnet 4 with a full classification prompt. This is the "no optimization" reference point.

**Optimized (routed):**
1. Every ticket is first classified by **Claude Haiku 4.5** (cheap, fast tier).
2. If Haiku classifies the ticket as `simple`, that's the final answer, no further calls.
3. If Haiku flags it as `complex`, the ticket is escalated to **Claude Sonnet 4** for a second, more careful pass. The strong model's answer becomes final.

This mirrors a real support workflow: most tickets are routine (password resets, order status, FAQ questions) and don't need a frontier model to handle correctly. Only genuinely ambiguous or high-stakes tickets (multiple tangled issues, frustrated/escalation-risk language) warrant the expensive model's attention.

## Evaluation

Each of the 18 synthetic tickets was hand-labeled with a ground-truth classification (`simple` or `complex`) before any model saw them. Both the baseline and optimized runs were scored against this same answer key, so the cost comparison and the accuracy comparison are both apples-to-apples.

## Tech stack

- **Python** — pipeline, prompt construction, cost calculation
- **OpenRouter API** (OpenAI-compatible client) — unified access to multiple model providers
- **Claude Haiku 4.5** — cheap/fast tier
- **Claude Sonnet 4** — strong/escalation tier
- **Tableau** — cost and accuracy visualization

## Project structure

```
ticket-triage-agent/
├── tickets.py              # 18 synthetic support tickets
├── ground_truth.py         # hand-labeled correct classifications
├── baseline.py             # every ticket → Sonnet 4
├── routed.py               # tiered routing: Haiku 4.5 → escalate to Sonnet 4 if needed
├── merge_results.py        # combines both runs into one long-format CSV for Tableau
├── results/
│   ├── baseline_results.csv
│   ├── routed_results.csv
│   └── tableau_data.csv
└── README.md
```

## Running it

```bash
pip install openai python-dotenv
```

Add an OpenRouter API key to a `.env` file:
```
OPENROUTER_API_KEY=your-key-here
```

Then run the baseline, the routed version, and merge the results:
```bash
python3 baseline.py
python3 routed.py
python3 merge_results.py
```

## Notes and next steps

- The ticket set is intentionally small (18 tickets) and synthetic, built to demonstrate the routing architecture and cost-measurement methodology clearly. The same pipeline generalizes to any classification-then-escalate task (invoice validation, content moderation, document review) and to larger, real datasets.
- A natural extension: testing additional model pairs (e.g. open-weight models as the cheap tier) to compare cost/accuracy tradeoffs across providers, not just across tiers within one provider.
