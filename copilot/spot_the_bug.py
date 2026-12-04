"""Task 2: Spot the bug.

Copilot suggested the function below from its docstring. It looks right,
and it runs. It also has two bugs.

Your job:
  1. Read it line by line and decide what could go wrong.
  2. Prove each bug with a test in copilot/test_spot_the_bug.py.
     A good test fails now and passes once the bug is fixed.
  3. Fix the function, and run the tests again.

Hint: think about the edges of a month.
"""

from datetime import datetime, timedelta


def revenue_for_month(payments, year, month):
    """Total of the payment amounts made in one calendar month.

    payments is a list of dictionaries, each with a "payment_date"
    (a datetime) and an "amount" (a number). Returns the total,
    rounded to 2 decimal places.
    """
    start = datetime(year, month, 1)
    end = datetime(year, month + 1, 1) - timedelta(days=1)
    total = sum(p["amount"] for p in payments if start <= p["payment_date"] <= end)
    return round(total, 2)


SAMPLE_PAYMENTS = [
    {"payment_date": datetime(2022, 7, 31, 23, 15), "amount": 2.99},
    {"payment_date": datetime(2022, 8, 1, 0, 2), "amount": 4.99},
    {"payment_date": datetime(2022, 8, 15, 12, 30), "amount": 0.99},
    {"payment_date": datetime(2022, 8, 31, 9, 45), "amount": 5.99},
    {"payment_date": datetime(2022, 9, 1, 8, 0), "amount": 2.99},
]


if __name__ == "__main__":
    print("August 2022:", revenue_for_month(SAMPLE_PAYMENTS, 2022, 8))
