"""LogicVault: A Text-Based Challenge System Using Python."""
import time

import rooms
from leaderboard import save_score, show_leaderboard
from player import Player


def start_game():
    try:
        name = rooms.get_input("Enter your name:")
        while not name:
            print("Name cannot be empty.")
            name = rooms.get_input("Enter your name:")
    except rooms.QuitGame:
        print("Returning to menu.")
        return

    player = Player(name)
    start = time.time()
    try:
        for room in (rooms.room1, rooms.room2, rooms.room3, rooms.room4):
            room(player)
        taken = int(time.time() - start)
        player.finish(taken)
        print("\nYou escaped!")
        print(f"Time: {taken} s  Penalty: {player.penalties} s  "
              f"Escape time: {player.escape_time} s")
        save_score(player)
    except rooms.QuitGame:
        print("\nYou quit the game. No score saved.")


def main():
    while True:
        print("\n===== LOGICVAULT =====")
        print("1. Start game")
        print("2. View leaderboard")
        print("3. Exit")
        try:
            choice = input(">> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if choice == "1":
            start_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
