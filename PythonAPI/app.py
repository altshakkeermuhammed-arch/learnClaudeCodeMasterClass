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


# ---------------------------------------------------------------------------
# Arithmetic operations
# ---------------------------------------------------------------------------


def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: The first number.
        b: The second number.

    Returns:
        The sum of a and b.
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract one number from another.

    Args:
        a: The number to subtract from.
        b: The number to subtract.

    Returns:
        The result of a - b.
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: The first number.
        b: The second number.

    Returns:
        The product of a and b.
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Divide one number by another.

    Args:
        a: The dividend.
        b: The divisor.

    Returns:
        The result of a / b.

    Raises:
        ValueError: If b is zero.
    """
    # Guard against division by zero so the caller gets a friendly error.
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


# Menu key -> (display name, symbol, function that performs the operation).
OPERATIONS = {
    "1": ("Add", "+", add),
    "2": ("Subtract", "-", subtract),
    "3": ("Multiply", "*", multiply),
    "4": ("Divide", "/", divide),
}


# ---------------------------------------------------------------------------
# User interface helpers
# ---------------------------------------------------------------------------


def show_menu() -> None:
    """Print the calculator menu to the console.

    Quit is always listed first, followed by the operations in OPERATIONS.
    """
    print("\nBasic Calculator")
    print("----------------")
    print("0. Quit")
    # Build the operation list from OPERATIONS so the menu never gets out of sync.
    for key, (name, _symbol, _func) in OPERATIONS.items():
        print(f"{key}. {name}")


def read_number(prompt: str) -> float:
    """Prompt the user until a valid number is entered.

    Args:
        prompt: The text shown to the user when asking for input.

    Returns:
        The number entered, as a float.
    """
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            # Not a number: explain the problem and ask again.
            print(f"'{text}' is not a valid number. Please try again.")


def calculate(choice: str, a: float, b: float) -> str:
    """Run the chosen operation and format the outcome for display.

    Args:
        choice: A key of OPERATIONS (for example "1" for Add).
        a: The first operand.
        b: The second operand.

    Returns:
        A string such as "2.0 + 3.0 = 5.0", or an error message if the
        operation failed (for example, division by zero).
    """
    _name, symbol, func = OPERATIONS[choice]
    try:
        result = func(a, b)
    except ValueError as error:
        return f"Error: {error}"
    return f"{a} {symbol} {b} = {result}"


def main() -> None:
    """Run the calculator menu loop until the user chooses to quit."""
    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()
        # "0" and "q" both exit the program.
        if choice in ("0", "q"):
            print("Goodbye!")
            break
        # Anything that is not a known operation: show an error and re-prompt.
        if choice not in OPERATIONS:
            print("Invalid option. Please choose 0-4.")
            continue
        a = read_number("Enter first number: ")
        b = read_number("Enter second number: ")
        print(calculate(choice, a, b))


if __name__ == "__main__":
    main()
