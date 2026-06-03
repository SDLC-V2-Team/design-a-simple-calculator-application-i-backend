import pytest
from src.calculator import add, subtract, multiply, divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(3, 5) == -2
    assert subtract(0, 0) == 0


def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-2, 3) == -6
    assert multiply(0, 5) == 0


def test_divide():
    assert divide(6, 3) == 2.0
    assert divide(5, 2) == 2.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_repl_addition():
    import subprocess
    result = subprocess.run(
        ["python", "-m", "src.calculator"],
        input="2 + 3\nquit\n",
        capture_output=True,
        text=True
    )
    assert "5.0" in result.stdout

def test_repl_division():
    import subprocess
    result = subprocess.run(
        ["python", "-m", "src.calculator"],
        input="10 / 2\nquit\n",
        capture_output=True,
        text=True
    )
    assert "5.0" in result.stdout
