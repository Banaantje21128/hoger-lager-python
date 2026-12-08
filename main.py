import random

score = 0

def card_name(card):
    if card == 11:
        return "Jack"
    elif card == 12:
        return "Queen"
    elif card == 13:
        return "King"
    elif card == 14:
        return "Ace"
    else:
        return int(card)

start = input("Type start: ")

if start == "start":
    print("Game started")

cards = random.randint(2, 14)