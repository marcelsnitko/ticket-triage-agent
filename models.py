import requests
import csv

response = requests.get("https://openrouter.ai/api/v1/models")
data = response.json()["data"]

rows = []
for m in data:
    pricing = m.get("pricing", {})
    rows.append({
        "id": m.get("id"),
        "name": m.get("name"),
        "context_length": m.get("context_length"),
        "prompt_price_per_token": pricing.get("prompt"),
        "completion_price_per_token": pricing.get("completion"),
        "modality": m.get("architecture", {}).get("modality"),
    })

with open("openrouter_models.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved {len(rows)} models to openrouter_models.csv")