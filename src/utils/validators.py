"""Input validation utility module."""

import re
from datetime import datetime
from typing import Any, Dict, List, Optional, Sequence, Tuple


class Validators:
    """Provides common input validation operations."""

    @staticmethod
    def is_email(value: str) -> bool:
        """Validate an email address format."""
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, value))

    @staticmethod
    def is_url(value: str) -> bool:
        """Validate a URL format."""
        pattern = (
            r"^https?://"
            r"(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+"
            r"[a-zA-Z]{2,}"
            r"(?:/[^\s]*)?$"
        )
        return bool(re.match(pattern, value))

    @staticmethod
    def is_ip_address(value: str) -> bool:
        """Validate an IPv4 address."""
        parts = value.split(".")
        if len(parts) != 4:
            return False
        for part in parts:
            try:
                num = int(part)
                if num < 0 or num > 255:
                    return False
                if part != str(num):
                    return False
            except ValueError:
                return False
        return True

    @staticmethod
    def is_phone_number(value: str) -> bool:
        """Validate a phone number format (supports common US/international formats)."""
        pattern = r"^(\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}$"
        return bool(re.match(pattern, value.strip()))

    @staticmethod
    def is_credit_card(value: str) -> bool:
        """Validate a credit card number using the Luhn algorithm."""
        digits = value.replace(" ", "").replace("-", "")
        if not digits.isdigit() or len(digits) < 13 or len(digits) > 19:
            return False
        total = 0
        reverse_digits = digits[::-1]
        for i, digit in enumerate(reverse_digits):
            n = int(digit)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n
        return total % 10 == 0

    @staticmethod
    def is_strong_password(
        value: str,
        min_length: int = 8,
        require_upper: bool = True,
        require_lower: bool = True,
        require_digit: bool = True,
        require_special: bool = True,
    ) -> Tuple[bool, List[str]]:
        """Validate password strength and return (is_valid, list_of_issues)."""
        issues: List[str] = []
        if len(value) < min_length:
            issues.append(f"Must be at least {min_length} characters")
        if require_upper and not re.search(r"[A-Z]", value):
            issues.append("Must contain an uppercase letter")
        if require_lower and not re.search(r"[a-z]", value):
            issues.append("Must contain a lowercase letter")
        if require_digit and not re.search(r"\d", value):
            issues.append("Must contain a digit")
        if require_special and not re.search(r"[!@#$%^&*(),.?\":{}|<>]", value):
            issues.append("Must contain a special character")
        return (len(issues) == 0, issues)

    @staticmethod
    def is_date(value: str, fmt: str = "%Y-%m-%d") -> bool:
        """Validate a date string against a format."""
        try:
            datetime.strptime(value, fmt)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_in_range(
        value: float,
        min_val: Optional[float] = None,
        max_val: Optional[float] = None,
    ) -> bool:
        """Check if a numeric value is within an optional range."""
        if min_val is not None and value < min_val:
            return False
        if max_val is not None and value > max_val:
            return False
        return True

    @staticmethod
    def is_hex_color(value: str) -> bool:
        """Validate a hex color code (with or without #)."""
        pattern = r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$"
        return bool(re.match(pattern, value))

    @staticmethod
    def is_slug(value: str) -> bool:
        """Validate a URL slug."""
        pattern = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
        return bool(re.match(pattern, value))

    @staticmethod
    def is_json(value: str) -> bool:
        """Check if a string is valid JSON."""
        import json

        try:
            json.loads(value)
            return True
        except (json.JSONDecodeError, TypeError):
            return False

    @staticmethod
    def validate_schema(
        data: Dict, schema: Dict[str, type]
    ) -> Tuple[bool, List[str]]:
        """Validate a dictionary against a simple type schema.

        Args:
            data: The dictionary to validate.
            schema: A mapping of required keys to their expected types.

        Returns:
            A tuple of (is_valid, list_of_errors).
        """
        errors: List[str] = []
        for key, expected_type in schema.items():
            if key not in data:
                errors.append(f"Missing required key: {key}")
            elif not isinstance(data[key], expected_type):
                errors.append(
                    f"Key '{key}' expected {expected_type.__name__}, "
                    f"got {type(data[key]).__name__}"
                )
        return (len(errors) == 0, errors)

    @staticmethod
    def is_uuid(value: str) -> bool:
        """Validate a UUID v4 format."""
        pattern = (
            r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-"
            r"[89ab][0-9a-f]{3}-[0-9a-f]{12}$"
        )
        return bool(re.match(pattern, value, re.IGNORECASE))

    @staticmethod
    def sanitize_html(value: str) -> str:
        """Remove HTML tags from a string."""
        return re.sub(r"<[^>]+>", "", value)
