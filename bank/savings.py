def monthly_interest(balance, annual_rate):
    return balance * annual_rate / 12


def average_balance(balances):
    return sum(balances) / len(balances)


def project_savings(balance, annual_rate, months, fees=[]):
    for m in range(months):
        balance = balance + monthly_interest(balance, annual_rate)
    for f in fees:
        balance = balance - f
    return balance