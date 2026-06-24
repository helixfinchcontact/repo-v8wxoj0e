"""String manipulation utility module."""

import re
from typing import Dict, List, Optional


class StringUtils:
    """Provides common string manipulation operations."""

    @staticmethod
    def reverse(s: str) -> str:
        """Return the reversed string."""
        return s[::-1]

    @staticmethod
    def is_palindrome(s: str) -> bool:
        """Check if a string is a palindrome (case-insensitive, ignoring non-alphanumeric)."""
        cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
        return cleaned == cleaned[::-1]

    @staticmethod
    def count_words(s: str) -> int:
        """Count the number of words in a string."""
        return len(s.split()) if s.strip() else 0

    @staticmethod
    def capitalize_words(s: str) -> str:
        """Capitalize the first letter of each word."""
        return " ".join(word.capitalize() for word in s.split())

    @staticmethod
    def truncate(s: str, max_length: int, suffix: str = "...") -> str:
        """Truncate a string to max_length, appending suffix if truncated.

        Raises:
            ValueError: If max_length is negative.
        """
        if max_length < 0:
            raise ValueError("max_length must be non-negative")
        if len(s) <= max_length:
            return s
        if max_length <= len(suffix):
            return s[:max_length]
        return s[: max_length - len(suffix)] + suffix

    @staticmethod
    def slugify(s: str) -> str:
        """Convert a string to a URL-friendly slug."""
        s = s.lower().strip()
        s = re.sub(r"[^\w\s-]", "", s)
        s = re.sub(r"[\s_]+", "-", s)
        s = re.sub(r"-+", "-", s)
        return s.strip("-")

    @staticmethod
    def char_frequency(s: str) -> Dict[str, int]:
        """Return a dictionary of character frequencies."""
        freq: Dict[str, int] = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        return freq

    @staticmethod
    def is_anagram(s1: str, s2: str) -> bool:
        """Check if two strings are anagrams (case-insensitive)."""
        clean1 = re.sub(r"\s+", "", s1).lower()
        clean2 = re.sub(r"\s+", "", s2).lower()
        return sorted(clean1) == sorted(clean2)

    @staticmethod
    def caesar_cipher(text: str, shift: int) -> str:
        """Apply Caesar cipher encryption to a string."""
        result = []
        for char in text:
            if char.isalpha():
                base = ord("A") if char.isupper() else ord("a")
                shifted = (ord(char) - base + shift) % 26 + base
                result.append(chr(shifted))
            else:
                result.append(char)
        return "".join(result)

    @staticmethod
    def extract_emails(text: str) -> List[str]:
        """Extract all email addresses from a string."""
        pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        return re.findall(pattern, text)

    @staticmethod
    def extract_urls(text: str) -> List[str]:
        """Extract all URLs from a string."""
        pattern = r"https?://[^\s<>\"']+|www\.[^\s<>\"']+"
        return re.findall(pattern, text)

    @staticmethod
    def camel_to_snake(s: str) -> str:
        """Convert camelCase or PascalCase string to snake_case."""
        s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
        s = re.sub(r"([a-z\d])([A-Z])", r"\1_\2", s)
        return s.lower()

    @staticmethod
    def snake_to_camel(s: str, pascal: bool = False) -> str:
        """Convert snake_case string to camelCase or PascalCase."""
        components = s.split("_")
        if pascal:
            return "".join(x.capitalize() for x in components)
        return components[0] + "".join(x.capitalize() for x in components[1:])

    @staticmethod
    def wrap_text(text: str, width: int) -> str:
        """Wrap text to a specified width, breaking at word boundaries.

        Raises:
            ValueError: If width is not positive.
        """
        if width <= 0:
            raise ValueError("Width must be positive")
        words = text.split()
        lines: List[str] = []
        current_line: List[str] = []
        current_length = 0
        for word in words:
            if current_length + len(word) + (1 if current_line else 0) > width:
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [word]
                current_length = len(word)
            else:
                current_line.append(word)
                current_length += len(word) + (1 if len(current_line) > 1 else 0)
        if current_line:
            lines.append(" ".join(current_line))
        return "\n".join(lines)
