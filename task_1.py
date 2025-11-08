import requests
import json
from collections import defaultdict
from pathlib import Path

url = "https://indiaicpc.in/ranklist.json"
local_file = Path("ranklist.json")

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:118.0) Gecko/20100101 Firefox/118.0",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://indiaicpc.in/ranklist.html",
    "Connection": "keep-alive",
}

# Try fetching from web
print("📡 Fetching data from server...")
try:
    resp = requests.get(url, headers=headers, timeout=10)
    if resp.status_code == 200 and resp.text.strip().startswith("["):
        data = resp.json()
    else:
        raise Exception("Server response not JSON or 406 error.")
except Exception as e:
    print(f"⚠️ Could not fetch from server ({e}). Trying local file...")
    if not local_file.exists():
        print("❌ ranklist.json not found locally. Please download it manually.")
        exit(1)
    with open(local_file, "r", encoding="utf-8") as f:
        data = json.load(f)

print(f"✅ Loaded {len(data)} total teams")

# --- Filtering Logic ---
result = []
seen_institute = defaultdict(int)

for team in data:
    team["Rank"] = int(team["Rank"])

for team in data:
    rank = team["Rank"]
    inst = team["Institute"]

    if rank <= 30 or seen_institute[inst] < 2:
        result.append(team)
        seen_institute[inst] += 1

# Sort by original rank
result.sort(key=lambda x: x["Rank"])

# Assign new ranks (Actual Rank)
for i, team in enumerate(result, start=1):
    team["Actual Rank"] = i

print(f"✅ Filtered down to {len(result)} teams")

# Save final result
with open("filtered_ranklist.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=4, ensure_ascii=False)

print("💾 Saved as filtered_ranklist.json")
