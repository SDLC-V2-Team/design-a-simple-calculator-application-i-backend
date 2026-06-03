import pytest
from src.calculator import add, subtract, multiply, divide


def test_add_positive():
    """Happy path: adding two positive numbers."""
    result = add(2, 3)
    assert result == 5


def test_add_negative():
    """Edge case: adding negative numbers."""
    result = add(-1, -1)
    assert result == -2


def test_subtract_positive():
    """Happy path: subtracting a smaller positive number."""
    result = subtract(5, 3)
    assert result == 2


def test_multiply_positive():
    """Happy path: multiplying two positive numbers."""
    result = multiply(3, 4)
    assert result == 12


def test_multiply_by_zero():
    """Edge case: multiplying by zero."""
    result = multiply(5, 0)
    assert result == 0


def test_divide_happy():
    """Happy path: normal division."""
    result = divide(6, 3)
    assert result == 2.0


def test_divide_by_zero():
    """Error path: division by zero raises ZeroDivisionError with message."""
    with pytest.raises(ZeroDivisionError, match="Division by zero is undefined."):
        divide(1, 0)