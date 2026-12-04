"""Task 3 (stretch): Test.

dedupe_customers() is already written. Ask Copilot Chat to write pytest
tests for it, save them in copilot/test_customers.py, and run them.

Then judge the tests, not the function:
  - Do they try an empty list?
  - Do they try a customer with no email (None)?
  - Do they try duplicates that differ only in capitals, or in spaces?

If a case is missing, add it yourself. Do all the tests still pass?
"""


def dedupe_customers(customers):
    """Remove duplicate customers, keeping the first record for each email.

    customers is a list of dictionaries with an "email" key. Emails are
    compared ignoring capitals and spaces around them. Customers with no
    email are always kept, because there's nothing to match them on.
    """
    seen = set()
    unique = []
    for customer in customers:
        email = customer.get("email")
        if email is None:
            unique.append(customer)
            continue
        key = email.lower()
        if key not in seen:
            seen.add(key)
            unique.append(customer)
    return unique
