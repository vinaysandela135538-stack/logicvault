"""Leaderboard: save and show the five fastest players."""
import os
from datetime import datetime

LEADERBOARD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "leaderboard.txt")


def save_score(player):
    date = datetime.now().strftime("%Y-%m-%d %H:%M")
    try:
        with open(LEADERBOARD_FILE, "a") as f:
            f.write(f"{player.name},{player.escape_time},{date}\n")
    except OSError:
        print("Could not save the score.")


def load_scores():
    scores = []
    try:
        with open(LEADERBOARD_FILE, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) != 3:
                    continue
                try:
                    scores.append((parts[0], int(parts[1]), parts[2]))
                except ValueError:
                    continue      # skip corrupted lines
    except FileNotFoundError:
        pass
    scores.sort(key=lambda s: s[1])
    return scores[:5]


def show_leaderboard():
    scores = load_scores()
    print("\n===== TOP 5 FASTEST ESCAPES =====")
    if not scores:
        print("No scores yet. Be the first to escape!")
        return
    print(f"{'Rank':<6}{'Name':<15}{'Time (s)':<10}Date")
    for i, (name, t, date) in enumerate(scores, 1):
        print(f"{i:<6}{name:<15}{t:<10}{date}")
