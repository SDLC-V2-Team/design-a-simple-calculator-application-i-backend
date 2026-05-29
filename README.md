# Simple Calculator (CLI)

A minimal command-line calculator that performs basic arithmetic operations (addition, subtraction, multiplication, division) on two numbers.

## Prerequisites

- Python 3.8 or higher
- `pip` (to install testing tools)

## Installation

1. Clone the repository:
   ```
   git clone <repo-url>
   cd simple-calculator
   ```

2. (Optional) Install development dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the calculator REPL:

```
python -m src.main
```

Then enter commands in the following format:

```
<operator> <operand1> <operand2>
```

**Operators:**
- `+` addition
- `-` subtraction
- `*` multiplication
- `/` division

Examples:
```
calc> + 3 4
Result: 7.0
calc> * 2.5 3
Result: 7.5
calc> / 10 3
Result: 3.3333333333333335
calc> quit
```

## Running Tests

```
pytest -v
```

## License

This project is for demonstration purposes only.
