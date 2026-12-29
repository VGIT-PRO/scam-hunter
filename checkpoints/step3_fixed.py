import csv
import re


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def clean(rows):
    seen, good = set(), []
    for row in rows:
        row = {key: value.strip() for key, value in row.items()}
        row["label"] = row["label"].lower()
        if not row["message"]:                        # empty message
            continue
        if row["label"] not in ("scam", "legit"):     # unknown label
            continue
        if row["message"].lower() in seen:            # duplicate
            continue
        seen.add(row["message"].lower())
        good.append(row)
    return good


SIGNALS = {
    "urgent": 2, "immediately": 2, "verify": 2, "suspended": 2,
    "won": 2, "prize": 2, "fee": 2, "gift card": 3, "password": 1,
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
