import random


def roll():
    return random.randint(1, 6)


def roll_multiple(times):
    return [roll() for _ in range(times)]
