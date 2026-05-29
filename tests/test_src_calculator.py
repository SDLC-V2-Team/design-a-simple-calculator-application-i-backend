import pytest
from src.calculator import add, subtract, multiply, divide


class TestAdd:
    def test_add_happy_path(self):
        assert add(2.0, 3.0) == 5.0
        assert add(-1.0, 1.0) == 0.0
        assert add(0.0, 0.0) == 0.0
        assert add(2.5, 3.1) == 5.6


class TestSubtract:
    def test_subtract_happy_path(self):
        assert subtract(10.0, 4.0) == 6.0
        assert subtract(0.0, 5.0) == -5.0
        assert subtract(-3.0, -3.0) == 0.0


class TestMultiply:
    def test_multiply_happy_path(self):
        assert multiply(3.0, 7.0) == 21.0
        assert multiply(-2.0, 3.0) == -6.0
        assert multiply(0.0, 99.0) == 0.0


class TestDivide:
    def test_divide_happy_path(self):
        assert divide(8.0, 2.0) == 4.0
        assert divide(5.5, 2.0) == 2.75
        assert divide(-4.0, 2.0) == -2.0

    def test_divide_by_zero_raises_error(self):
        with pytest.raises(ZeroDivisionError, match="Division by zero is undefined."):
            divide(10.0, 0.0)

    def test_divide_zero_by_number(self):
        # edge case: numerator zero
        assert divide(0.0, 5.0) == 0.0
        assert divide(0.0, -2.0) == 0.0