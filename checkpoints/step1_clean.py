import csv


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


if __name__ == "__main__":
    raw = load("data/messages.csv")
    print(len(raw), "raw rows ->", len(clean(raw)), "clean rows")
