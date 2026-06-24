"""Comprehensive tests for string_utils module (38% -> target 100%)."""

import pytest
from src.utils.string_utils import StringUtils


class TestReverse:
    def test_basic(self):
        assert StringUtils.reverse("hello") == "olleh"

    def test_empty(self):
        assert StringUtils.reverse("") == ""

    def test_single_char(self):
        assert StringUtils.reverse("a") == "a"

    def test_palindrome(self):
        assert StringUtils.reverse("racecar") == "racecar"


class TestIsPalindrome:
    def test_simple_true(self):
        assert StringUtils.is_palindrome("racecar") is True

    def test_with_spaces_and_punctuation(self):
        assert StringUtils.is_palindrome("A man, a plan, a canal: Panama") is True

    def test_false(self):
        assert StringUtils.is_palindrome("hello") is False

    def test_empty(self):
        assert StringUtils.is_palindrome("") is True

    def test_mixed_case(self):
        assert StringUtils.is_palindrome("Madam") is True


class TestCountWords:
    def test_basic(self):
        assert StringUtils.count_words("hello world foo") == 3

    def test_empty(self):
        assert StringUtils.count_words("") == 0

    def test_whitespace_only(self):
        assert StringUtils.count_words("   ") == 0

    def test_single_word(self):
        assert StringUtils.count_words("hello") == 1


class TestCapitalizeWords:
    def test_basic(self):
        assert StringUtils.capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert StringUtils.capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert StringUtils.capitalize_words("hello") == "Hello"

    def test_all_lowercase(self):
        assert StringUtils.capitalize_words("foo bar baz") == "Foo Bar Baz"


class TestTruncate:
    def test_no_truncation_needed(self):
        assert StringUtils.truncate("hi", 10) == "hi"

    def test_truncated_with_suffix(self):
        assert StringUtils.truncate("hello world", 8) == "hello..."

    def test_truncated_short_max(self):
        assert StringUtils.truncate("hello", 2) == "he"

    def test_custom_suffix(self):
        assert StringUtils.truncate("hello world", 9, suffix="~") == "hello wo~"

    def test_negative_max_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            StringUtils.truncate("hello", -1)

    def test_zero_max(self):
        assert StringUtils.truncate("hello", 0) == ""


class TestSlugify:
    def test_basic(self):
        assert StringUtils.slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert StringUtils.slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert StringUtils.slugify("hello   world") == "hello-world"

    def test_leading_trailing_hyphens(self):
        assert StringUtils.slugify("--hello--") == "hello"

    def test_underscores(self):
        assert StringUtils.slugify("hello_world") == "hello-world"


class TestCharFrequency:
    def test_basic(self):
        freq = StringUtils.char_frequency("aab")
        assert freq == {"a": 2, "b": 1}

    def test_empty(self):
        assert StringUtils.char_frequency("") == {}

    def test_spaces_counted(self):
        freq = StringUtils.char_frequency("a b")
        assert freq[" "] == 1


class TestIsAnagram:
    def test_true(self):
        assert StringUtils.is_anagram("listen", "silent") is True

    def test_false(self):
        assert StringUtils.is_anagram("hello", "world") is False

    def test_case_insensitive(self):
        assert StringUtils.is_anagram("Listen", "Silent") is True

    def test_with_spaces(self):
        assert StringUtils.is_anagram("the eyes", "they see") is True


class TestCaesarCipher:
    def test_shift_one(self):
        assert StringUtils.caesar_cipher("abc", 1) == "bcd"

    def test_wrap_around(self):
        assert StringUtils.caesar_cipher("xyz", 3) == "abc"

    def test_preserves_case(self):
        assert StringUtils.caesar_cipher("Hello", 1) == "Ifmmp"

    def test_non_alpha_unchanged(self):
        assert StringUtils.caesar_cipher("Hello, World!", 1) == "Ifmmp, Xpsme!"

    def test_negative_shift(self):
        assert StringUtils.caesar_cipher("bcd", -1) == "abc"


class TestExtractEmails:
    def test_single_email(self):
        result = StringUtils.extract_emails("Contact us at info@example.com")
        assert result == ["info@example.com"]

    def test_multiple_emails(self):
        result = StringUtils.extract_emails("a@b.com and c@d.org")
        assert len(result) == 2

    def test_no_emails(self):
        assert StringUtils.extract_emails("no emails here") == []


class TestExtractUrls:
    def test_single_url(self):
        result = StringUtils.extract_urls("Visit https://example.com today")
        assert result == ["https://example.com"]

    def test_multiple_urls(self):
        text = "See http://a.com and https://b.org"
        result = StringUtils.extract_urls(text)
        assert len(result) == 2

    def test_no_urls(self):
        assert StringUtils.extract_urls("no urls here") == []


class TestCamelToSnake:
    def test_camel(self):
        assert StringUtils.camel_to_snake("camelCase") == "camel_case"

    def test_pascal(self):
        assert StringUtils.camel_to_snake("PascalCase") == "pascal_case"

    def test_consecutive_caps(self):
        assert StringUtils.camel_to_snake("getHTTPResponse") == "get_http_response"

    def test_already_snake(self):
        assert StringUtils.camel_to_snake("already_snake") == "already_snake"


class TestSnakeToCamel:
    def test_camel(self):
        assert StringUtils.snake_to_camel("hello_world") == "helloWorld"

    def test_pascal(self):
        assert StringUtils.snake_to_camel("hello_world", pascal=True) == "HelloWorld"

    def test_single_word(self):
        assert StringUtils.snake_to_camel("hello") == "hello"

    def test_single_word_pascal(self):
        assert StringUtils.snake_to_camel("hello", pascal=True) == "Hello"


class TestWrapText:
    def test_basic(self):
        result = StringUtils.wrap_text("hello world foo bar", 11)
        lines = result.split("\n")
        assert len(lines) >= 2
        assert all(len(line) <= 11 for line in lines)

    def test_no_wrap_needed(self):
        assert StringUtils.wrap_text("hi", 80) == "hi"

    def test_single_long_word(self):
        result = StringUtils.wrap_text("superlongword next", 5)
        assert "superlongword" in result

    def test_invalid_width(self):
        with pytest.raises(ValueError, match="positive"):
            StringUtils.wrap_text("hello", 0)

    def test_negative_width(self):
        with pytest.raises(ValueError, match="positive"):
            StringUtils.wrap_text("hello", -1)
