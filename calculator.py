"""
Basic Calculator Program - Week 1 Python Internship Assignment.

Asks the user for two numbers and an arithmetic operator (+, -, *, /),
performs the calculation, prints the result, and handles division by zero.
"""


def format_number(value: float) -> str:
    """Format whole-number floats without trailing .0 for cleaner display."""
    if value.is_integer():
        return str(int(value))
    return str(round(value, 6))


def calculate(num1: float, num2: float, operator: str) -> float | None:
    """Perform the selected arithmetic operation or display an error message."""
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return None
        return num1 / num2
    else:
        print(f"Error: Invalid operator '{operator}'. Please choose +, -, *, or /.")
        return None


def main() -> None:
    """Prompt the user for two numbers and an operator, then display the answer."""
    print("=== Simple Python Calculator ===")
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Error: Invalid input. Please enter valid numeric values.")
        return

    operator = input("Enter an operator (+, -, *, /): ").strip()
    result = calculate(num1, num2, operator)

    if result is not None:
        print(
            f"Result: {format_number(num1)} {operator} {format_number(num2)} = {format_number(result)}"
        )


if __name__ == "__main__":
    main()
