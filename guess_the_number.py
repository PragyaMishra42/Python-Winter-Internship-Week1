"""
Guess the Number Game - Week 2 Python Internship Assignment.
Uses a while loop and the random module to let the user guess a secret number
between 1 and 100, displaying Too High / Too Low and counting attempts.
"""

import random


def play_game(low: int = 1, high: int = 100) -> None:
    """Run an interactive number guessing game between low and high."""
    secret_number = random.randint(low, high)
    attempts = 0

    print("=== Guess the Number Game ===")
    print(f"I have chosen a secret number between {low} and {high}. Can you guess it?\n")

    while True:
        try:
            guess = int(input(f"Enter your guess ({low}-{high}): "))
        except ValueError:
            print("Invalid input! Please enter a valid integer.")
            continue

        if not (low <= guess <= high):
            print(f"Out of range! Please enter a number between {low} and {high}.")
            continue

        attempts += 1

        if guess > secret_number:
            print("Too High! Try a smaller number.")
        elif guess < secret_number:
            print("Too Low! Try a larger number.")
        else:
            print(
                f"Congratulations! You guessed the number {secret_number} in {attempts} tries!"
            )
            break


if __name__ == "__main__":
    play_game()
