# main.py
import time
import random
from datetime import datetime
from hanoi import rules, display, solver, scores


def watch_solver(n):
    pegs = rules.new_game(n)
    moves = []
    solver.solve(n, "A", "C", "B", moves)

    print(f"\nSolving {n} disks in {len(moves)} moves "
          f"(formula: 2^{n} - 1 = {solver.count_moves(n)})\n")
    display.draw(pegs, n)

    for step, (src, dst) in enumerate(moves, start=1):
        time.sleep(1.25)
        rules.move_disk(pegs, src, dst)
        print(f"Move {step}: {src} -> {dst}")
        display.draw(pegs, n)

    print("Solved!\n")


def ask_disk_count():
    while True:
        text = input("How many disks? (1-6): ")
        if text.isdigit() and 1 <= int(text) <= 6:
            return int(text)
        print("Please enter a number from 1 to 6.")


def main():
    while True:
        print("=== Tower of Hanoi ===")
        print("1. Play (you move the disks)")
        print("2. Watch the solver")
        print("3. Surprise me (random disk count)")
        print("4. High scores")
        print("5. Quit")
        choice = input("Choose: ")

        if choice == "1":
            play_and_record(ask_disk_count())
        elif choice == "2":
            watch_solver(ask_disk_count())
        elif choice == "3":
            n = random.randint(2, 5)
            print(f"\nThe dice picked {n} disks!")
            play_and_record(n)
        elif choice == "4":
            show_scores()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose 1 to 5.\n")


def play(n):
    pegs = rules.new_game(n)
    move_count = 0
    start = datetime.now()

    print("\nMove all disks from A to C. Type a move like 'A C', or 'Q' to give up.\n")
    display.draw(pegs, n)

    while not rules.has_won(pegs, n):
        text = input("Your move (from to): ").strip().upper()

        if text == "Q":
            print("You gave up. Back to the menu.\n")
            return

        parts = text.split()
        if len(parts) != 2 or parts[0] not in pegs or parts[1] not in pegs:
            print("Type two peg letters from A, B, C, like: A C")
            continue

        source, target = parts
        if source == target or not rules.is_valid_move(pegs, source, target):
            print("Illegal move. You need a disk on the source, and you can't put a bigger disk on a smaller one.")
            continue

        rules.move_disk(pegs, source, target)
        move_count += 1
        display.draw(pegs, n)

    elapsed = datetime.now() - start
    best = solver.count_moves(n)
    print(f"You won in {move_count} moves and {elapsed.seconds} seconds!")
    print(f"The minimum possible is {best} moves.")
    if move_count == best:
        print("Perfect game!\n")
    else:
        print(f"You used {move_count - best} extra moves.\n")

    return move_count, elapsed.seconds


def play_and_record(n):
    result = play(n)
    if result is not None:
        moves, seconds = result
        scores.save_score(n, moves, seconds)
        print("Score saved!\n")


def show_scores():
    rows = scores.read_scores()
    if not rows:
        print("No scores yet. Play a game first!\n")
        return
    print("\nDate & time           Disks  Moves  Seconds")
    for stamp, disks, moves, seconds in rows[-10:]:
        print(f"{stamp}  {disks:>5}  {moves:>5}  {seconds:>7}")
    print()



if __name__ == "__main__":
    main()