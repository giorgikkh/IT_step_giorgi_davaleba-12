import random
from functools import wraps


def commission(func):
    @wraps(func)
    def wrapper(balance, amount):
        fee = 1
        if balance < amount + fee:
            return "შეცდომა: არასაკმარისი თანხა"
        return func(balance - fee, amount)
    return wrapper


@commission
def transaction(balance, amount):
    return balance - amount


for _ in range(1):
    balance = random.randint(1, 100)
    amount = random.randint(1, 100)
    result = transaction(balance, amount)
    print(f"Balance: {balance}, Amount: {amount} -> {result}")