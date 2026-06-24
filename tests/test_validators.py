"""Comprehensive tests for validators module (30% -> target 100%)."""

import pytest
from src.utils.validators import Validators


class TestIsEmail:
    def test_valid_simple(self):
        assert Validators.is_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert Validators.is_email("first.last@example.com") is True

    def test_valid_with_plus(self):
        assert Validators.is_email("user+tag@example.com") is True

    def test_valid_subdomain(self):
        assert Validators.is_email("user@mail.example.com") is True

    def test_invalid_no_at(self):
        assert Validators.is_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert Validators.is_email("user@") is False

    def test_invalid_no_tld(self):
        assert Validators.is_email("user@example") is False

    def test_invalid_spaces(self):
        assert Validators.is_email("user @example.com") is False


class TestIsUrl:
    def test_valid_http(self):
        assert Validators.is_url("http://example.com") is True

    def test_valid_https(self):
        assert Validators.is_url("https://example.com") is True

    def test_valid_with_path(self):
        assert Validators.is_url("https://example.com/path/to/page") is True

    def test_valid_subdomain(self):
        assert Validators.is_url("https://sub.example.com") is True

    def test_invalid_no_scheme(self):
        assert Validators.is_url("example.com") is False

    def test_invalid_ftp(self):
        assert Validators.is_url("ftp://example.com") is False

    def test_invalid_empty(self):
        assert Validators.is_url("") is False


class TestIsIpAddress:
    def test_valid_localhost(self):
        assert Validators.is_ip_address("127.0.0.1") is True

    def test_valid_common(self):
        assert Validators.is_ip_address("192.168.1.1") is True

    def test_valid_zeros(self):
        assert Validators.is_ip_address("0.0.0.0") is True

    def test_valid_max(self):
        assert Validators.is_ip_address("255.255.255.255") is True

    def test_invalid_too_few_octets(self):
        assert Validators.is_ip_address("192.168.1") is False

    def test_invalid_too_many_octets(self):
        assert Validators.is_ip_address("192.168.1.1.1") is False

    def test_invalid_out_of_range(self):
        assert Validators.is_ip_address("256.0.0.1") is False

    def test_invalid_negative(self):
        assert Validators.is_ip_address("-1.0.0.1") is False

    def test_invalid_leading_zeros(self):
        assert Validators.is_ip_address("01.02.03.04") is False

    def test_invalid_letters(self):
        assert Validators.is_ip_address("abc.def.ghi.jkl") is False


class TestIsPhoneNumber:
    def test_valid_plain(self):
        assert Validators.is_phone_number("1234567890") is True

    def test_valid_dashes(self):
        assert Validators.is_phone_number("123-456-7890") is True

    def test_valid_dots(self):
        assert Validators.is_phone_number("123.456.7890") is True

    def test_valid_parens(self):
        assert Validators.is_phone_number("(123) 456-7890") is True

    def test_valid_country_code(self):
        assert Validators.is_phone_number("+1 123-456-7890") is True

    def test_invalid_too_short(self):
        assert Validators.is_phone_number("12345") is False

    def test_invalid_letters(self):
        assert Validators.is_phone_number("abc-def-ghij") is False


class TestIsCreditCard:
    def test_valid_visa(self):
        assert Validators.is_credit_card("4111111111111111") is True

    def test_valid_with_spaces(self):
        assert Validators.is_credit_card("4111 1111 1111 1111") is True

    def test_valid_with_dashes(self):
        assert Validators.is_credit_card("4111-1111-1111-1111") is True

    def test_valid_mastercard(self):
        assert Validators.is_credit_card("5500000000000004") is True

    def test_invalid_bad_luhn(self):
        assert Validators.is_credit_card("4111111111111112") is False

    def test_invalid_too_short(self):
        assert Validators.is_credit_card("411111") is False

    def test_invalid_letters(self):
        assert Validators.is_credit_card("abcdefghijklmnop") is False

    def test_invalid_too_long(self):
        assert Validators.is_credit_card("41111111111111111111") is False


class TestIsStrongPassword:
    def test_strong_password(self):
        is_valid, issues = Validators.is_strong_password("Str0ng!Pass")
        assert is_valid is True
        assert issues == []

    def test_too_short(self):
        is_valid, issues = Validators.is_strong_password("Ab1!")
        assert is_valid is False
        assert any("at least" in i for i in issues)

    def test_no_uppercase(self):
        is_valid, issues = Validators.is_strong_password("lowercase1!")
        assert is_valid is False
        assert any("uppercase" in i for i in issues)

    def test_no_lowercase(self):
        is_valid, issues = Validators.is_strong_password("UPPERCASE1!")
        assert is_valid is False
        assert any("lowercase" in i for i in issues)

    def test_no_digit(self):
        is_valid, issues = Validators.is_strong_password("NoDigits!")
        assert is_valid is False
        assert any("digit" in i for i in issues)

    def test_no_special(self):
        is_valid, issues = Validators.is_strong_password("NoSpecial1")
        assert is_valid is False
        assert any("special" in i for i in issues)

    def test_custom_min_length(self):
        is_valid, _ = Validators.is_strong_password(
            "Ab1!", min_length=4
        )
        assert is_valid is True

    def test_disable_requirements(self):
        is_valid, _ = Validators.is_strong_password(
            "simple",
            min_length=4,
            require_upper=False,
            require_digit=False,
            require_special=False,
        )
        assert is_valid is True


class TestIsDate:
    def test_valid_iso_format(self):
        assert Validators.is_date("2024-01-15") is True

    def test_invalid_format(self):
        assert Validators.is_date("15/01/2024") is False

    def test_valid_custom_format(self):
        assert Validators.is_date("15/01/2024", fmt="%d/%m/%Y") is True

    def test_invalid_date(self):
        assert Validators.is_date("2024-13-01") is False

    def test_empty_string(self):
        assert Validators.is_date("") is False


class TestIsInRange:
    def test_in_range(self):
        assert Validators.is_in_range(5, min_val=0, max_val=10) is True

    def test_below_min(self):
        assert Validators.is_in_range(-1, min_val=0) is False

    def test_above_max(self):
        assert Validators.is_in_range(11, max_val=10) is False

    def test_no_bounds(self):
        assert Validators.is_in_range(999999) is True

    def test_at_boundary(self):
        assert Validators.is_in_range(0, min_val=0, max_val=10) is True
        assert Validators.is_in_range(10, min_val=0, max_val=10) is True


class TestIsHexColor:
    def test_valid_six_digit_with_hash(self):
        assert Validators.is_hex_color("#ff0000") is True

    def test_valid_three_digit_with_hash(self):
        assert Validators.is_hex_color("#f00") is True

    def test_valid_without_hash(self):
        assert Validators.is_hex_color("ff0000") is True

    def test_valid_uppercase(self):
        assert Validators.is_hex_color("#FF0000") is True

    def test_invalid_wrong_length(self):
        assert Validators.is_hex_color("#ff00") is False

    def test_invalid_characters(self):
        assert Validators.is_hex_color("#gggggg") is False


class TestIsSlug:
    def test_valid_simple(self):
        assert Validators.is_slug("hello-world") is True

    def test_valid_single_word(self):
        assert Validators.is_slug("hello") is True

    def test_valid_with_numbers(self):
        assert Validators.is_slug("post-123") is True

    def test_invalid_uppercase(self):
        assert Validators.is_slug("Hello-World") is False

    def test_invalid_spaces(self):
        assert Validators.is_slug("hello world") is False

    def test_invalid_special_chars(self):
        assert Validators.is_slug("hello_world") is False


class TestIsJson:
    def test_valid_object(self):
        assert Validators.is_json('{"key": "value"}') is True

    def test_valid_array(self):
        assert Validators.is_json("[1, 2, 3]") is True

    def test_valid_string(self):
        assert Validators.is_json('"hello"') is True

    def test_valid_number(self):
        assert Validators.is_json("42") is True

    def test_invalid(self):
        assert Validators.is_json("{invalid}") is False

    def test_empty(self):
        assert Validators.is_json("") is False


class TestValidateSchema:
    def test_valid_schema(self):
        data = {"name": "John", "age": 30}
        schema = {"name": str, "age": int}
        is_valid, errors = Validators.validate_schema(data, schema)
        assert is_valid is True
        assert errors == []

    def test_missing_key(self):
        data = {"name": "John"}
        schema = {"name": str, "age": int}
        is_valid, errors = Validators.validate_schema(data, schema)
        assert is_valid is False
        assert any("Missing" in e for e in errors)

    def test_wrong_type(self):
        data = {"name": "John", "age": "thirty"}
        schema = {"name": str, "age": int}
        is_valid, errors = Validators.validate_schema(data, schema)
        assert is_valid is False
        assert any("expected" in e for e in errors)

    def test_empty_data_with_schema(self):
        data = {}
        schema = {"name": str}
        is_valid, errors = Validators.validate_schema(data, schema)
        assert is_valid is False

    def test_empty_schema(self):
        data = {"name": "John"}
        schema = {}
        is_valid, errors = Validators.validate_schema(data, schema)
        assert is_valid is True


class TestIsUuid:
    def test_valid_uuid_v4(self):
        assert Validators.is_uuid("550e8400-e29b-41d4-a716-446655440000") is True

    def test_valid_uppercase(self):
        assert Validators.is_uuid("550E8400-E29B-41D4-A716-446655440000") is True

    def test_invalid_wrong_version(self):
        assert Validators.is_uuid("550e8400-e29b-51d4-a716-446655440000") is False

    def test_invalid_format(self):
        assert Validators.is_uuid("not-a-uuid") is False

    def test_invalid_missing_dashes(self):
        assert Validators.is_uuid("550e8400e29b41d4a716446655440000") is False


class TestSanitizeHtml:
    def test_removes_tags(self):
        assert Validators.sanitize_html("<p>Hello</p>") == "Hello"

    def test_removes_multiple_tags(self):
        result = Validators.sanitize_html("<b>bold</b> and <i>italic</i>")
        assert result == "bold and italic"

    def test_no_tags(self):
        assert Validators.sanitize_html("plain text") == "plain text"

    def test_nested_tags(self):
        result = Validators.sanitize_html("<div><p>nested</p></div>")
        assert result == "nested"

    def test_self_closing_tags(self):
        result = Validators.sanitize_html("line<br/>break")
        assert result == "linebreak"
