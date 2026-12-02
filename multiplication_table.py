"""
Multiplication Table Program - Week 2 Python Internship Assignment.
Asks the user for a number and prints its multiplication table (1 to 10) using a for loop.
"""


def format_number(value: float) -> str:
    """Format whole-number floats without trailing .0 for cleaner display."""
    return str(int(value)) if value.is_integer() else str(round(value, 4))


def print_multiplication_table(number: float, limit: int = 10) -> None:
    """Print the multiplication table of the given number from 1 to limit."""
    display_num = format_number(number)
    print(f"\n--- Multiplication Table of {display_num} ---")
    for multiplier in range(1, limit + 1):
        product = number * multiplier
        print(f"{display_num} x {multiplier:2d} = {format_number(product)}")


def main() -> None:
    """Prompt the user for a number and display its multiplication table."""
    print("=== Multiplication Table Generator ===")
    try:
        user_number = float(input("Enter a number to generate its multiplication table: "))
    except ValueError:
        print("Error: Invalid input. Please enter a valid numeric value.")
        return

    print_multiplication_table(user_number)


if __name__ == "__main__":
    main()
