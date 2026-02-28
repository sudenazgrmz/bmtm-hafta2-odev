import pytest
from calculator import Calculator


class TestAbsolute:

    def setup_method(self):
        self.calc = Calculator()

    def test_absolute_positive(self):
        assert self.calc.absolute(5) == 5

    def test_absolute_negative(self):
        assert self.calc.absolute(-5) == 5

    def test_absolute_zero(self):
        assert self.calc.absolute(0) == 0

    def test_absolute_float(self):
        assert self.calc.absolute(-3.5) == 3.5

    def test_absolute_invalid_type(self):
        with pytest.raises(TypeError):
            self.calc.absolute("abc")


class TestFactorial:

    def setup_method(self):
        self.calc = Calculator()

    def test_factorial_zero(self):
        assert self.calc.factorial(0) == 1

    def test_factorial_one(self):
        assert self.calc.factorial(1) == 1

    def test_factorial_five(self):
        assert self.calc.factorial(5) == 120

    def test_factorial_negative(self):
        with pytest.raises(ValueError):
            self.calc.factorial(-3)

    def test_factorial_float(self):
        with pytest.raises(TypeError):
            self.calc.factorial(3.5)