RATES = {"USD": 25400, "EUR": 27300, "JPY": 170}


def to_vnd(amount, currency):
    return amount * RATES[currency]


def from_vnd(amount, currency):
    return amount / RATES[currency]


def convert(amount, src, dst):
    vnd = to_vnd(amount, src)
    return from_vnd(vnd, dst)


if __name__ == "__main__":
    print(convert(100, "USD", "JPY"))