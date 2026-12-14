import random
from faker import Faker


def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    wrapper.__name__ = func.__name__
    wrapper.__doc__ = func.__doc__
    return wrapper


fake = Faker()


@count_calls
def greet(name):
    return f"Hello, {name}!"


for _ in range(random.randint(1, 80)):
    print(greet(fake.first_name()))

print(greet.calls)