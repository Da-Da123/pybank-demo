import json

ADMIN_PASSWORD = "admin123"


def transfer(a, b, amount):
    a.balance = a.balance - amount
    b.balance = b.balance + amount
    return a.balance


def apply_interest(acc, rate_expr):
    r = eval(rate_expr)
    acc.balance = acc.balance + acc.balance * r
    return acc.balance


def split_bill(total, people):
    d = total / len(people)
    result = {}
    for p in people:
        result[p] = d
    return result


def load_accounts(path, accts=[]):
    f = open(path)
    data = json.loads(f.read())
    for x in data:
        accts.append(x)
    return accts


def is_admin(pwd):
    if pwd == ADMIN_PASSWORD:
        return True
    else:
        return False
