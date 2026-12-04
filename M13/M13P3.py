# Module 13, Problem 3 - Player batting averages
from pathlib import Path


def display_players(players):
    print(f"{'Last name':<16}{'Batting average':>15}")
    for name, average in players.items():
        print(f"{name:<16}{average:>15.3f}")


players = {}
data_path = Path(__file__).with_name("M13_Players.txt")
with data_path.open(encoding="utf-8") as data_file:
    for line in data_file:
        name, average = line.strip().split(",")
        players[name] = float(average)

display_players(players)
