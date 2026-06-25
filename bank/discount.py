def apply_discount(price, percent):
    return price - price * percent / 100


def average_price(prices):
    return sum(prices) / len(prices)


def final_price(price, percent, taxes=[]):
    p = apply_discount(price, percent)
    for t in taxes:
        p = p + p * t / 100
    return p