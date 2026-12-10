import random

score = 0

def card_name(cards):
    if cards == 11:
        return "Jack"
    elif cards == 12:
        return "Queen"
    elif cards == 13:
        return "King"
    elif cards == 14:
        return "Ace"
    else:
        return int(cards)

start = input("Press any key to start: ")


life = 3
card = random.randint(2, 14)

print(f"Current Card: {card_name(card)}")

print("Type H or L for Higher or Lower or (stop) to finish: ")

while True:
    guess = input()

    if guess == "stop":
        print(f"Score: {score}")
        break

    if guess not in ["h", "l"]:
        print("Invalid input")
        continue

    next_card = random.randint(2, 14)

    print(f"{card_name(next_card)}")


    if guess == "h":
        if next_card >= card:
            card = next_card
            score += 1
            continue
        elif life > 0:
            life -= 1
            card = next_card
            print(f"{life} life's")
            continue
        elif next_card == card:
            score += 1
            continue
        else:
            print("Loser")
            print(f"Score: {score}")
            break

    if guess == "l":
        if next_card <= card:
            card = next_card
            score += 1
            continue
        elif life > 0:
            life -= 1
            card = next_card
            print(f"{life} life's")
            continue
        elif next_card == card:
            score += 1
            continue
        else:
            print("Loser")
            print(f"Score: {score}")
            break
