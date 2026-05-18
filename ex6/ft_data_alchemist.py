import random


def main() -> None:
    players = ["Alice", "bob", "Charlie", "Emma", "dylan", "Omar",
               "Gregory", "john", "kevin", "Liam"]
    all_players_captilz = [p.capitalize() for p in players]
    captlize_players = [p for p in players if p.capitalize()]
    players_scores = {p: random.randint(0, 1000) for p in players}
    avg_score = sum(players_scores.values()) / len(players_scores)
    player_up_avg = {p: s for p, s in players_scores.items() if s > avg_score}
    print("=== Game Data Alchemist ===")
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {all_players_captilz}")
    print(f"New list of capitalized names only: {captlize_players}")
    print(f"Score dict: {players_scores}")
    print(f"Score average is {avg_score}")
    print(f"High scores: {player_up_avg}")


if __name__ == "__main__":
    main()