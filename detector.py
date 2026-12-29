"""Scam Hunter - your file. Run it with:  python detector.py"""
import csv


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def clean(rows):
    good = []
    for row in rows:
        # TODO 1: strip spaces from every value
        # TODO 2: make the label lowercase
        # TODO 3: skip empty messages and unknown labels
        # TODO 4: skip duplicates (hint: a set called seen)
        good.append(row)
    return good


if __name__ == "__main__":
    raw = load("data/messages.csv")
    print(len(raw), "raw rows ->", len(clean(raw)), "clean rows")
