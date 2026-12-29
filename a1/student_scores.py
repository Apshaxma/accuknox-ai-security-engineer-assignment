"""Fetch student test scores from a REST API and plot them as a bar chart."""

import argparse
import statistics

import matplotlib.pyplot as plt
import requests


REAL_SCORES_URL = (
    "https://raw.githubusercontent.com/Apshaxma/"
    "accuknox-ai-security-engineer-assignment/master/student_scores.json"
)


def fetch_scores(url: str) -> dict[str, float]:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    payload = response.json()
    records = payload if isinstance(payload, list) else payload.get("students")
    if not isinstance(records, list):
        raise ValueError("API response must be a JSON array or contain a students array")

    scores = {}
    for record in records:
        name = record.get("name") or record.get("student")
        score = record.get("score")
        if name is not None and isinstance(score, (int, float)):
            scores[str(name)] = float(score)
    if not scores:
        raise ValueError("No records with string name/student and numeric score fields found")
    return scores


def plot_scores(scores: dict[str, float], output: str) -> None:
    plt.figure(figsize=(9, 5))
    plt.bar(scores.keys(), scores.values(), color="#4C78A8")
    plt.xlabel("Student")
    plt.ylabel("Test score")
    plt.title("Student Test Scores")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(output, dpi=160)
    print(f"Chart saved to {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--url",
        default=REAL_SCORES_URL,
        help="API URL; each JSON item must contain name/student and score.",
    )
    parser.add_argument("--output", default="student_scores.png")
    args = parser.parse_args()

    scores = fetch_scores(args.url)
    average = statistics.fmean(scores.values())
    print(f"Students: {len(scores)}")
    print(f"Average score: {average:.2f}")
    plot_scores(scores, args.output)


if __name__ == "__main__":
    main()
