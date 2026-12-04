"""Tests for Task 1. Don't change this file: change transforms.py until these pass.

Run from the repository folder:  pytest copilot/test_transforms.py
"""

from decimal import Decimal

from transforms import clean_email, full_name, parse_amount, rental_days


def test_full_name_title_case():
    assert full_name("MARY", "SMITH") == "Mary Smith"


def test_full_name_strips_spaces():
    assert full_name("  LINDA ", "WILLIAMS  ") == "Linda Williams"


def test_clean_email_lower_and_strip():
    assert clean_email("  Mary.Smith@SakilaCustomer.org ") == "mary.smith@sakilacustomer.org"


def test_clean_email_none_and_blank():
    assert clean_email(None) is None
    assert clean_email("   ") is None


def test_clean_email_without_at_sign():
    assert clean_email("mary.smith.sakilacustomer.org") is None


def test_parse_amount_with_pound_sign_and_comma():
    assert parse_amount("£1,234.50") == Decimal("1234.50")


def test_parse_amount_plain_number():
    assert parse_amount("4.99") == Decimal("4.99")


def test_parse_amount_none_and_blank():
    assert parse_amount(None) is None
    assert parse_amount("") is None


def test_rental_days_counts_whole_days():
    assert rental_days("2022-08-01 10:00:00", "2022-08-04 09:00:00") == 2


def test_rental_days_same_day():
    assert rental_days("2022-08-01 10:00:00", "2022-08-01 18:30:00") == 0


def test_rental_days_not_returned():
    assert rental_days("2022-08-20 23:30:32", "") is None
    assert rental_days("2022-08-20 23:30:32", None) is None
