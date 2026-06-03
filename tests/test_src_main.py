import pytest
from src.main import repl

def _set_mocks(monkeypatch, inputs_list):
    """Set up mocked calculator functions and input iterator."""
    monkeypatch.setattr('src.main.add', lambda a, b: a + b)
    monkeypatch.setattr('src.main.subtract', lambda a, b: a - b)
    monkeypatch.setattr('src.main.multiply', lambda a, b: a * b)
    def mock_divide(a, b):
        if b == 0:
            raise ZeroDivisionError("division by zero")
        return a / b
    monkeypatch.setattr('src.main.divide', mock_divide)

    iterator = iter(inputs_list)
    monkeypatch.setattr('builtins.input', lambda prompt=None: next(iterator))

def test_repl_happy_path(monkeypatch, capsys):
    """Test valid +, -, *, / operations."""
    test_cases = [
        ("+ 5 3", "Result: 8.0"),
        ("- 10 4", "Result: 6.0"),
        ("* 7 6", "Result: 42.0"),
        ("/ 20 5", "Result: 4.0"),
    ]
    for op_expr, expected in test_cases:
        _set_mocks(monkeypatch, [op_expr, "quit"])
        repl()
        captured = capsys.readouterr().out
        assert expected in captured

def test_repl_division_by_zero(monkeypatch, capsys):
    """Division by zero should print error and continue."""
    _set_mocks(monkeypatch, ["/ 1 0", "quit"])
    repl()
    captured = capsys.readouterr().out
    assert "Error: division by zero" in captured

def test_repl_unknown_operator(monkeypatch, capsys):
    """Unknown operator prints a specific message."""
    _set_mocks(monkeypatch, ["^ 1 2", "quit"])
    repl()
    captured = capsys.readouterr().out
    assert "Unknown operator: ^. Use +, -, *, /" in captured

def test_repl_invalid_number(monkeypatch, capsys):
    """Non-numeric input should print invalid number message."""
    _set_mocks(monkeypatch, ["+ abc 2", "quit"])
    repl()
    captured = capsys.readouterr().out
    assert "Invalid number. Please enter numeric values." in captured

def test_repl_empty_input(monkeypatch, capsys):
    """Empty input should be skipped without error."""
    _set_mocks(monkeypatch, ["", "quit"])
    repl()
    captured = capsys.readouterr().out
    # The prompt "calc> " appears, but no usage error or result
    assert "Usage:" not in captured
    assert "Error:" not in captured
    assert "Result:" not in captured

def test_repl_keyboard_interrupt(monkeypatch, capsys):
    """KeyboardInterrupt should print goodbye and exit."""
    monkeypatch.setattr('src.main.add', lambda a, b: a + b)
    monkeypatch.setattr('src.main.subtract', lambda a, b: a - b)
    monkeypatch.setattr('src.main.multiply', lambda a, b: a * b)
    monkeypatch.setattr('src.main.divide', lambda a, b: a / b)

    # First input raises KeyboardInterrupt to break the loop
    monkeypatch.setattr('builtins.input', lambda prompt=None: (_ for _ in ()).throw(KeyboardInterrupt))
    repl()
    captured = capsys.readouterr().out
    assert "Goodbye!" in captured


def test_repl_quit_command(monkeypatch, capsys):
    """Entering 'quit' should print goodbye and exit."""
    _set_mocks(monkeypatch, ["quit"])
    repl()
    captured = capsys.readouterr().out
    assert "Goodbye!" in captured