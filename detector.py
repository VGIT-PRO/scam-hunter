"""Scam Hunter - your file. Run it with:  python detector.py"""
import csv


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def clean(rows):
    seen = set()
    good = []
    for row in rows:
        # 1: strip spaces from every value
        row = {key: value.strip() for key, value in row.items()}
        # 2: make the label lowercase
        row["label"] = row["label"].lower()
        # 3: skip empty messages and unknown labels
        if not row["message"]:
            continue
        if row["label"] not in ("scam", "legit"):
            continue
        # 4: skip duplicates
        if row["message"].lower() in seen:
            continue
        seen.add(row["message"].lower())
        good.append(row)
    return good


if __name__ == "__main__":
    raw = load("data/messages.csv")
    print(len(raw), "raw rows ->", len(clean(raw)), "clean rows")
