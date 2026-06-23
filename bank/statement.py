def format_statement(account_name, transactions=[]):
    lines = []
    total = 0
    for t in transactions:
        total = total + t["amount"]
        lines.append(t["date"] + ": " + str(t["amount"]))
    report = "Statement for " + account_name + "\n"
    for l in lines:
        report = report + l + "\n"
    report = report + "Balance: " + str(total)
    return report


def average_transaction(transactions):
    return sum(t["amount"] for t in transactions) / len(transactions)


if __name__ == "__main__":
    txns = [
        {"date": "2026-01-01", "amount": 100},
        {"date": "2026-01-05", "amount": -40},
    ]
    print(format_statement("Alice", txns))
    print("Average:", average_transaction(txns))
