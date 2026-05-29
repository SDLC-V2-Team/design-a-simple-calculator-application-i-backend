#!/usr/bin/env python3
"""Command-line calculator REPL entry point."""

from src.calculator import add, subtract, multiply, divide


def repl():
    """Run the REPL loop."""
    print("Simple Calculator (type 'quit' to exit)")
    print("Operations: +, -, *, /")
    while True:
        try:
            line = input("calc> ").strip()
            if line.lower() == 'quit':
                break
            if not line:
                continue
            # Parse input: operator followed by two numbers
            parts = line.split()
            if len(parts) != 3:
                print("Usage: <operator> <operand1> <operand2>")
                continue
            op, a_str, b_str = parts
            a = float(a_str)
            b = float(b_str)
            if op == '+':
                result = add(a, b)
            elif op == '-':
                result = subtract(a, b)
            elif op == '*':
                result = multiply(a, b)
            elif op == '/':
                result = divide(a, b)
            else:
                print(f"Unknown operator: {op}. Use +, -, *, /")
                continue
            print(f"Result: {result}")
        except ValueError:
            print("Invalid number. Please enter numeric values.")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == '__main__':
    repl()
