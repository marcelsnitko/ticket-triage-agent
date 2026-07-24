from dotenv import load_dotenv
import os
import csv
import time
import json
import re
from tickets import tickets
from ground_truth import ground_truth
from openai import OpenAI


load_dotenv()
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

MODEL = "anthropic/claude-sonnet-4"  # strong model for the baseline


def build_prompt(subject, body):
    return f"""Read this customer support ticket. Classify it as:
- "simple": can be handled with a routine response, no deep judgment needed
- "complex": needs careful review before responding (multiple issues, ambiguity, escalation risk, frustration)

Give a one-sentence reason for your classification.

Ticket:
Subject: {subject}
Body: {body}

Respond in JSON with fields: classification, reason."""


def call_model(subject, body, retries=3):
    prompt = build_prompt(subject, body)
    for attempt in range(retries):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
            )
            return response
        except Exception as e:
            print(f"  attempt {attempt + 1} failed: {e}")
            time.sleep(5)
    return None


def parse_model_output(raw_text):
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text.strip())
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        print(f"  JSON parse failed: {e}")
        return None


results = []

for ticket_id, ticket in tickets.items():
    print(f"Processing {ticket_id}...")
    response = call_model(ticket["subject"], ticket["body"])
    if response is None:
        print(f"  {ticket_id} failed after retries, skipping")
        continue

    content = response.choices[0].message.content
    parsed = parse_model_output(content)

    predicted = parsed.get("classification") if parsed else "PARSE_ERROR"
    actual = ground_truth.get(ticket_id)

    results.append({
        "ticket_id": ticket_id,
        "input_tokens": response.usage.prompt_tokens,
        "output_tokens": response.usage.completion_tokens,
        "predicted": predicted,
        "actual": actual,
        "correct": predicted == actual,
        "reason": parsed.get("reason") if parsed else None,
        "raw_output": content,
    })

if results:
    with open("baseline_results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    total_correct = sum(r["correct"] for r in results)
    print(f"\nSaved {len(results)} results to baseline_results.csv")
    print(f"Accuracy: {total_correct}/{len(results)}")
else:
    print("No results to save.")