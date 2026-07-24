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

CHEAP_MODEL = "anthropic/claude-haiku-4.5"
STRONG_MODEL = "anthropic/claude-sonnet-4"


def build_prompt(subject, body):
    return f"""Read this customer support ticket. Classify it as:
- "simple": can be handled with a routine response, no deep judgment needed
- "complex": needs careful review before responding (multiple issues, ambiguity, escalation risk, frustration)

Give a one-sentence reason for your classification.

Ticket:
Subject: {subject}
Body: {body}

Respond in JSON with fields: classification, reason."""


def call_model(model, subject, body, retries=3):
    prompt = build_prompt(subject, body)
    for attempt in range(retries):
        try:
            response = client.chat.completions.create(
                model=model,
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

    # Step 1: always try the cheap model first
    cheap_response = call_model(CHEAP_MODEL, ticket["subject"], ticket["body"])
    if cheap_response is None:
        print(f"  {ticket_id} failed on cheap model, skipping")
        continue

    cheap_content = cheap_response.choices[0].message.content
    cheap_parsed = parse_model_output(cheap_content)
    cheap_classification = cheap_parsed.get("classification") if cheap_parsed else "PARSE_ERROR"

    cheap_input_tokens = cheap_response.usage.prompt_tokens
    cheap_output_tokens = cheap_response.usage.completion_tokens
    strong_input_tokens = 0
    strong_output_tokens = 0

    escalated = False
    final_classification = cheap_classification
    final_reason = cheap_parsed.get("reason") if cheap_parsed else None
    model_used = CHEAP_MODEL

    # Step 2: only escalate if the cheap model flagged it complex
    if cheap_classification == "complex":
        escalated = True
        strong_response = call_model(STRONG_MODEL, ticket["subject"], ticket["body"])
        if strong_response is not None:
            strong_content = strong_response.choices[0].message.content
            strong_parsed = parse_model_output(strong_content)
            final_classification = strong_parsed.get("classification") if strong_parsed else "PARSE_ERROR"
            final_reason = strong_parsed.get("reason") if strong_parsed else None
            strong_input_tokens = strong_response.usage.prompt_tokens
            strong_output_tokens = strong_response.usage.completion_tokens
            model_used = STRONG_MODEL

    actual = ground_truth.get(ticket_id)

    results.append({
        "ticket_id": ticket_id,
        "cheap_input_tokens": cheap_input_tokens,
        "cheap_output_tokens": cheap_output_tokens,
        "strong_input_tokens": strong_input_tokens,
        "strong_output_tokens": strong_output_tokens,
        "total_input_tokens": cheap_input_tokens + strong_input_tokens,
        "total_output_tokens": cheap_output_tokens + strong_output_tokens,
        "escalated": escalated,
        "model_used": model_used,
        "predicted": final_classification,
        "actual": actual,
        "correct": final_classification == actual,
        "reason": final_reason,
    })

if results:
    with open("routed_results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)
    total_correct = sum(r["correct"] for r in results)
    total_escalated = sum(r["escalated"] for r in results)
    print(f"\nSaved {len(results)} results to routed_results.csv")
    print(f"Accuracy: {total_correct}/{len(results)}")
    print(f"Escalated to strong model: {total_escalated}/{len(results)}")
else:
    print("No results to save.")