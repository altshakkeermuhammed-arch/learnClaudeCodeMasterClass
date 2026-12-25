"""
File:        app.py
Description: Basic command-line calculator with a menu-driven interface.
Operations:  Add, Subtract, Multiply, Divide (division by zero is reported
             as an error instead of crashing).
Usage:       python app.py
             Choose 0 (or q) to quit, 1-4 to pick an operation.

Author:      Muhammed Shakkeer
Created:     2026-12-24
Modified:    2026-12-25
Version:     1.0.0

Copyright (c) 2026 Muhammed Shakkeer. All rights reserved.
"""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the result of subtracting b from a."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


OPERATIONS = {
    "1": ("Add", "+", add),
    "2": ("Subtract", "-", subtract),
    "3": ("Multiply", "*", multiply),
    "4": ("Divide", "/", divide),
}


def show_menu() -> None:
    """Print the calculator menu."""
    print("\nBasic Calculator")
    print("----------------")
    print("0. Quit")
    for key, (name, _symbol, _func) in OPERATIONS.items():
        print(f"{key}. {name}")


def read_number(prompt: str) -> float:
    """Ask the user for a number until a valid one is entered."""
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print(f"'{text}' is not a valid number. Please try again.")


def calculate(choice: str, a: float, b: float) -> str:
    """Run the chosen operation and return the result as a display string."""
    _name, symbol, func = OPERATIONS[choice]
    try:
        result = func(a, b)
    except ValueError as error:
        return f"Error: {error}"
    return f"{a} {symbol} {b} = {result}"


def main() -> None:
    """Run the calculator menu loop until the user quits."""
    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()
        if choice in ("0", "q"):
            print("Goodbye!")
            break
        if choice not in OPERATIONS:
            print("Invalid option. Please choose 0-4.")
            continue
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        print(calculate(choice, a, b))


if __name__ == "__main__":
    main()
