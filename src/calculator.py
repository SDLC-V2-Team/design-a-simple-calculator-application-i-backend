"""Core arithmetic operations for the simple calculator."""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference a - b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient a / b.

    Raises ZeroDivisionError if b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Division by zero is undefined.")
    return a / b


def main():
    """Run the calculator REPL."""
    print("Simple Calculator")
    print("Operations: add, subtract, multiply, divide")
    while True:
        operation = input("Enter operation (or 'quit' to exit): ").strip().lower()
        if operation == "quit":
            break
        if operation not in ("add", "subtract", "multiply", "divide"):
            print("Unknown operation. Try again.")
            continue
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Invalid number. Please enter numeric values.")
            continue
        try:
            if operation == "add":
                result = add(a, b)
            elif operation == "subtract":
                result = subtract(a, b)
            elif operation == "multiply":
                result = multiply(a, b)
            elif operation == "divide":
                result = divide(a, b)
            print(f"Result: {result}")
        except ZeroDivisionError as e:
            print(e)


if __name__ == "__main__":
    main()
