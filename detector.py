"""Scam Hunter - your file. Run it with:  python detector.py"""
import csv
import re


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


SIGNALS = {
    "urgent": 2, "immediately": 2, "verify": 2, "suspended": 2,
    "won": 2, "prize": 2, "fee": 2, "gift card": 3, "password": 1,
    "refund": 1, "new number": 2, "money": 1,
    "guaranteed": 2, "double": 1,
}
LIMIT = 3


def score(message):
    text = message.lower()
    return sum(pts for word, pts in SIGNALS.items()
               if re.search(rf"\b{re.escape(word)}\b", text))


def predict(message):
    return "scam" if score(message) >= LIMIT else "legit"


def evaluate(rows):
    wrong = [r for r in rows if predict(r["message"]) != r["label"]]
    return len(rows) - len(wrong), wrong


if __name__ == "__main__":
    rows = clean(load("data/messages.csv"))
    right, wrong = evaluate(rows)
    print(f"{right} of {len(rows)} correct")
    for r in wrong:
        print(f"  missed: [{r['label']}] {r['message']}")
        
