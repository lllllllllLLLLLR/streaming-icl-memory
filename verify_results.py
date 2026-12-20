"""Recompute accuracy from individual answers without a model or API."""
import csv
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent / "results"


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def verify():
    runs = defaultdict(list)
    for row in read("results_qwen_streambench.csv"):
        key = row["model"], row["baseline"]
        if row["feedback"] not in {"0", "1"}:
            raise ValueError(f"Unexpected feedback for {key}")
        runs[key].append(int(row["feedback"]))
    summary = read("summary_qwen_streambench.csv")
    if len(runs) != 6 or len(summary) != len(runs):
        raise ValueError("Expected six runs")
    for row in summary:
        key = row["model"], row["baseline"]
        scores = runs.pop(key)
        total = len(scores)
        accuracy = sum(scores) / total
        if total != 92 or total != int(row["total"]) or not math.isclose(accuracy, float(row["accuracy"])):
            raise ValueError(f"Summary mismatch for {key}")
        print(*key, f"{sum(scores)}/{total} ({accuracy:.2%})")


if __name__ == "__main__":
    verify()
