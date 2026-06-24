"""Comprehensive tests for calculator module (42% -> target 100%)."""

import pytest
from src.utils.calculator import Calculator


class TestBasicArithmetic:
    def test_add_integers(self):
        assert Calculator.add(2, 3) == 5

    def test_add_floats(self):
        assert Calculator.add(1.5, 2.5) == 4.0

    def test_add_negative(self):
        assert Calculator.add(-1, -2) == -3

    def test_subtract(self):
        assert Calculator.subtract(5, 3) == 2

    def test_subtract_negative_result(self):
        assert Calculator.subtract(3, 5) == -2

    def test_multiply(self):
        assert Calculator.multiply(4, 3) == 12

    def test_multiply_by_zero(self):
        assert Calculator.multiply(5, 0) == 0

    def test_divide(self):
        assert Calculator.divide(10, 2) == 5.0

    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            Calculator.divide(1, 0)

    def test_divide_float_result(self):
        assert Calculator.divide(7, 2) == 3.5


class TestPower:
    def test_basic(self):
        assert Calculator.power(2, 3) == 8

    def test_zero_exponent(self):
        assert Calculator.power(5, 0) == 1

    def test_negative_exponent(self):
        assert Calculator.power(2, -1) == 0.5


class TestSqrt:
    def test_perfect_square(self):
        assert Calculator.sqrt(9) == 3.0

    def test_zero(self):
        assert Calculator.sqrt(0) == 0.0

    def test_non_perfect(self):
        assert abs(Calculator.sqrt(2) - 1.41421356) < 0.0001

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            Calculator.sqrt(-1)


class TestFactorial:
    def test_zero(self):
        assert Calculator.factorial(0) == 1

    def test_positive(self):
        assert Calculator.factorial(5) == 120

    def test_one(self):
        assert Calculator.factorial(1) == 1

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            Calculator.factorial(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            Calculator.factorial(3.5)


class TestAverage:
    def test_basic(self):
        assert Calculator.average([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert Calculator.average([42]) == 42.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            Calculator.average([])

    def test_floats(self):
        assert Calculator.average([1.0, 2.0]) == 1.5


class TestMedian:
    def test_odd_count(self):
        assert Calculator.median([1, 3, 2]) == 2.0

    def test_even_count(self):
        assert Calculator.median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert Calculator.median([7]) == 7.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty"):
            Calculator.median([])

    def test_unsorted_input(self):
        assert Calculator.median([5, 1, 3]) == 3.0


class TestGcd:
    def test_basic(self):
        assert Calculator.gcd(12, 8) == 4

    def test_coprime(self):
        assert Calculator.gcd(7, 13) == 1

    def test_same_number(self):
        assert Calculator.gcd(5, 5) == 5

    def test_with_zero(self):
        assert Calculator.gcd(0, 5) == 5


class TestLcm:
    def test_basic(self):
        assert Calculator.lcm(4, 6) == 12

    def test_coprime(self):
        assert Calculator.lcm(3, 7) == 21

    def test_same_number(self):
        assert Calculator.lcm(5, 5) == 5

    def test_with_zero(self):
        assert Calculator.lcm(0, 5) == 0


class TestIsPrime:
    def test_primes(self):
        for p in [2, 3, 5, 7, 11, 13, 17, 29, 31]:
            assert Calculator.is_prime(p) is True

    def test_not_prime(self):
        for n in [0, 1, 4, 6, 8, 9, 15, 25]:
            assert Calculator.is_prime(n) is False

    def test_negative(self):
        assert Calculator.is_prime(-5) is False

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            Calculator.is_prime(3.5)


class TestFibonacci:
    def test_zero(self):
        assert Calculator.fibonacci(0) == []

    def test_one(self):
        assert Calculator.fibonacci(1) == [0]

    def test_six(self):
        assert Calculator.fibonacci(6) == [0, 1, 1, 2, 3, 5]

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            Calculator.fibonacci(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integer"):
            Calculator.fibonacci(3.5)


class TestClamp:
    def test_within_range(self):
        assert Calculator.clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert Calculator.clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert Calculator.clamp(15, 0, 10) == 10

    def test_at_boundary(self):
        assert Calculator.clamp(0, 0, 10) == 0
        assert Calculator.clamp(10, 0, 10) == 10

    def test_invalid_range_raises(self):
        with pytest.raises(ValueError, match="min_val must be"):
            Calculator.clamp(5, 10, 0)
