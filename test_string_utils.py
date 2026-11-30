import pytest
from string_utils import StringUtils

string = StringUtils()


@pytest.mark.parametrize(
    "input_text, expected_output",
    [
        ("привет", "Привет"),
        ("hello", "Hello"),
    ],
)
def test_capitalize_pozitive(input_text, expected_output):
    assert string.capitalize(input_text) == expected_output


@pytest.mark.parametrize(
    "input_text, expected_output",
    [
        (" Привет", "Привет"),
        ("    hello", "hello"),
    ],
)
def test_trim_pozitive(input_text, expected_output):
    assert string.trim(input_text) == expected_output


@pytest.mark.parametrize(
    "input_text, symbol, expected_output",
    [
        ("привет", "р", True),
        ("привет", "c", False),
    ],
)
def test_contains_pozitive(input_text, symbol, expected_output):
    assert string.contains(input_text, symbol) == expected_output


@pytest.mark.parametrize(
    "input_text, symbol, expected_output",
    [
        ("Приветь", "ь", "Привет"),
        ("Примвет", "м", "Привет"),
    ],
)
def test_delete_symbol_pozitive(input_text, symbol, expected_output):
    assert string.delete_symbol(input_text, symbol) == expected_output


@pytest.mark.parametrize(
    "input_text, expected_output",
    [
        ("Привет", "Привет"),
        ("123", "123"),
    ],
)
def test_capitalize_negative(input_text, expected_output):
    assert string.capitalize(input_text) == expected_output


@pytest.mark.parametrize(
    "input_text, expected_output",
    [
        ("Привет", "Привет"),
        ("     ", ""),
    ],
)
def test_trim_negative(input_text, expected_output):
    assert string.trim(input_text) == expected_output


@pytest.mark.parametrize(
    "input_text, symbol, expected_output",
    [
        ("160832", "3", True),
        ("", "o", False),
    ],
)
def test_contains_negative(input_text, symbol, expected_output):
    assert string.contains(input_text, symbol) == expected_output


@pytest.mark.parametrize(
    "input_text, symbol, expected_output",
    [
        ("Приветь", "еть", "Прив"),
        ("Привет", "", "Привет"),
    ],
)
def test_delete_symbol_negative(input_text, symbol, expected_output):
    assert string.delete_symbol(input_text, symbol) == expected_output
