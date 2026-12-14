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

print(f"\n\033[31mCurrent Card: {card_name(card)}\033[0m")

print("\n\033[34mType H or L for Higher or Lower or (stop) to finish\033[0m: ")

while True:
    guess = input()

    if guess == "stop":
        print(f"Score: {score}")
        break

    if guess not in ["h", "l", "R", "N"]:
        print("Invalid input")
        continue

    next_card = random.randint(2, 14)

    print(f"\n\33[31m{card_name(next_card)}\033[0m")


    if guess == "h":
        if score == 52:
            print("\nNo card left")
            print(f"Final Score: {score}")
            break
        elif next_card >= card:
            card = next_card
            score += 1
            continue
        elif life > 0:
            life -= 1
            card = next_card
            print(f"{life} ♥ left")
            continue
        elif next_card == card:
            score += 1
            continue
        else:
            print("\nGame over")
            print(f"Score: {score}")
            break

    if guess == "l":
        if score == 52:
            print("\nNo card left")
            print(f"Final Score: {score}")
            break
        elif next_card <= card:
            card = next_card
            score += 1
            continue
        elif life > 0:
            life -= 1
            card = next_card
            print(f"{life} ♥ left")
            continue
        elif next_card == card:
            score += 1
            continue
        else:
            print("\nGame over")
            print(f"Score: {score}")
            break

    restart = input("Press R to restart: ")

    if guess == "R":
        score = 0
        life = 3
        card = random.randint(2, 14)

        print(f"\n\033[31mCurrent Card: {card_name(card)}\033[0m")
        print("\n\033[34mType H or L for Higher or Lower or (stop) to finish\033[0m: ")

    elif restart == "N":
        print("\nGame ended")
    break