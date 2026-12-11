# hanoi/scores.py
from datetime import datetime

SCORE_FILE = "scores.txt"


def save_score(disks, moves, seconds):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(SCORE_FILE, "a") as f:
        f.write(f"{stamp},{disks},{moves},{seconds}\n")


def read_scores():
    try:
        with open(SCORE_FILE) as f:
            return [line.strip().split(",") for line in f if line.strip()]
    except FileNotFoundError:
        return []