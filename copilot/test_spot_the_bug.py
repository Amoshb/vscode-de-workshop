"""Tests for Task 2. One test is here to start you off: it passes.

Add a test for each bug you find. Run from the repository folder:

    pytest copilot/test_spot_the_bug.py
"""

from datetime import datetime

from spot_the_bug import revenue_for_month


def test_payment_in_the_middle_of_the_month():
    payments = [{"payment_date": datetime(2022, 8, 15, 12, 30), "amount": 0.99}]
    assert revenue_for_month(payments, 2022, 8) == 0.99
