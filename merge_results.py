import csv

# Pricing per million tokens
PRICING = {
    "anthropic/claude-sonnet-4": {"input": 3.0, "output": 15.0},
    "anthropic/claude-haiku-4.5": {"input": 1.0, "output": 5.0},
}

def cost(model, input_tokens, output_tokens):
    p = PRICING[model]
    return (input_tokens * p["input"] / 1_000_000) + (output_tokens * p["output"] / 1_000_000)


rows = []

# --- Baseline: every ticket went straight to Sonnet 4 ---
with open("baseline_results.csv", newline="") as f:
    for row in csv.DictReader(f):
        model = "anthropic/claude-sonnet-4"
        input_tokens = int(row["input_tokens"])
        output_tokens = int(row["output_tokens"])
        rows.append({
            "ticket_id": row["ticket_id"],
            "version": "baseline",
            "model": model,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "cost": round(cost(model, input_tokens, output_tokens), 6),
            "correct": row["correct"],
        })

# --- Optimized: one row for the cheap-tier call, plus a second row if it escalated ---
with open("routed_results.csv", newline="") as f:
    for row in csv.DictReader(f):
        cheap_model = "anthropic/claude-haiku-4.5"
        cheap_in = int(row["cheap_input_tokens"])
        cheap_out = int(row["cheap_output_tokens"])

        rows.append({
            "ticket_id": row["ticket_id"],
            "version": "optimized",
            "model": cheap_model,
            "input_tokens": cheap_in,
            "output_tokens": cheap_out,
            "cost": round(cost(cheap_model, cheap_in, cheap_out), 6),
            "correct": row["correct"],
        })

        if row["escalated"] == "True":
            strong_model = "anthropic/claude-sonnet-4"
            strong_in = int(row["strong_input_tokens"])
            strong_out = int(row["strong_output_tokens"])
            rows.append({
                "ticket_id": row["ticket_id"],
                "version": "optimized",
                "model": strong_model,
                "input_tokens": strong_in,
                "output_tokens": strong_out,
                "cost": round(cost(strong_model, strong_in, strong_out), 6),
                "correct": row["correct"],
            })

# --- Save merged long-format file ---
with open("tableau_data.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved {len(rows)} rows to tableau_data.csv")

# Quick sanity check totals
for version in ("baseline", "optimized"):
    total = sum(r["cost"] for r in rows if r["version"] == version)
    print(f"{version}: ${total:.4f}")