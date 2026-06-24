"""Mathematical operations utility module."""

import math
from typing import List, Optional, Union

Number = Union[int, float]


class Calculator:
    """Provides common mathematical operations."""

    @staticmethod
    def add(a: Number, b: Number) -> Number:
        """Return the sum of two numbers."""
        return a + b

    @staticmethod
    def subtract(a: Number, b: Number) -> Number:
        """Return the difference of two numbers."""
        return a - b

    @staticmethod
    def multiply(a: Number, b: Number) -> Number:
        """Return the product of two numbers."""
        return a * b

    @staticmethod
    def divide(a: Number, b: Number) -> float:
        """Return the quotient of two numbers.

        Raises:
            ZeroDivisionError: If b is zero.
        """
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    @staticmethod
    def power(base: Number, exponent: Number) -> Number:
        """Return base raised to the exponent."""
        return base ** exponent

    @staticmethod
    def sqrt(n: Number) -> float:
        """Return the square root of a non-negative number.

        Raises:
            ValueError: If n is negative.
        """
        if n < 0:
            raise ValueError("Cannot compute square root of a negative number")
        return math.sqrt(n)

    @staticmethod
    def factorial(n: int) -> int:
        """Return the factorial of a non-negative integer.

        Raises:
            ValueError: If n is negative.
            TypeError: If n is not an integer.
        """
        if not isinstance(n, int):
            raise TypeError("Factorial requires an integer")
        if n < 0:
            raise ValueError("Factorial is not defined for negative numbers")
        return math.factorial(n)

    @staticmethod
    def average(numbers: List[Number]) -> float:
        """Return the arithmetic mean of a list of numbers.

        Raises:
            ValueError: If the list is empty.
        """
        if not numbers:
            raise ValueError("Cannot compute average of an empty list")
        return sum(numbers) / len(numbers)

    @staticmethod
    def median(numbers: List[Number]) -> float:
        """Return the median of a list of numbers.

        Raises:
            ValueError: If the list is empty.
        """
        if not numbers:
            raise ValueError("Cannot compute median of an empty list")
        sorted_nums = sorted(numbers)
        n = len(sorted_nums)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
        return float(sorted_nums[mid])

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Return the greatest common divisor of two integers."""
        return math.gcd(a, b)

    @staticmethod
    def lcm(a: int, b: int) -> int:
        """Return the least common multiple of two integers."""
        if a == 0 or b == 0:
            return 0
        return abs(a * b) // math.gcd(a, b)

    @staticmethod
    def is_prime(n: int) -> bool:
        """Check if a number is prime.

        Raises:
            TypeError: If n is not an integer.
        """
        if not isinstance(n, int):
            raise TypeError("is_prime requires an integer")
        if n < 2:
            return False
        if n < 4:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    @staticmethod
    def fibonacci(n: int) -> List[int]:
        """Return the first n Fibonacci numbers.

        Raises:
            ValueError: If n is negative.
            TypeError: If n is not an integer.
        """
        if not isinstance(n, int):
            raise TypeError("fibonacci requires an integer")
        if n < 0:
            raise ValueError("fibonacci requires a non-negative integer")
        if n == 0:
            return []
        if n == 1:
            return [0]
        fibs = [0, 1]
        for _ in range(2, n):
            fibs.append(fibs[-1] + fibs[-2])
        return fibs

    @staticmethod
    def clamp(value: Number, min_val: Number, max_val: Number) -> Number:
        """Clamp a value between a minimum and maximum.

        Raises:
            ValueError: If min_val > max_val.
        """
        if min_val > max_val:
            raise ValueError("min_val must be <= max_val")
        return max(min_val, min(value, max_val))
