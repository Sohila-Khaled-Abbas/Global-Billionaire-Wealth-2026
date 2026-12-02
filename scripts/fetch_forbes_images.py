import csv
import requests

URL = (
    "https://www.forbes.com/forbesapi/person/rtb/0/-estWorthPrev/true.json"
    "?fields=rank,personName,squareImage&limit=25"
)
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

resp = requests.get(URL, headers=HEADERS, timeout=20)
resp.raise_for_status()
persons = resp.json().get("personList", {}).get("personsLists", [])

with open("data/forbes_top_images.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["rank", "person_name", "image_url"])
    writer.writeheader()
    for p in persons:
        img = p.get("squareImage") or ""
        if img.startswith("//"):
            img = "https:" + img
        writer.writerow({
            "rank": p.get("rank"),
            "person_name": p.get("personName", ""),
            "image_url": img,
        })

print(f"Saved {len(persons)} rows to data/forbes_top_images.csv")