import random

RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
RESET = '\033[0m'

card = random.randint(2, 14)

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

print(f"\n{CYAN}Current Card: {card_name(card)}{RESET}")

print(f"\n{BLUE}Type H or L for Higher or Lower to start or Quit{RESET}: ")


# noinspection shadowing-names
def game():
    score = 0
    life = 3
    card = random.randint(2, 14)

    while True:

        guess = input()
        guess = guess.lower()

        if guess == "quit":
            print(f"{YELLOW}Score: {score}{RESET}")
            exit()

        if guess not in ["h", "l", "r"]:
            print(f"{RED}Invalid input{RESET}")
            continue

        next_card = random.randint(2, 14)

        print(f"\n{MAGENTA}{card_name(next_card)}{RESET}")

        if guess == "h":
            if score == 52:
                print("\nNo card left")
                print(f"{YELLOW}Final Score: {score}{RESET}")
                break
            elif next_card >= card:
                card = next_card
                score += 1
                continue
            elif life > 0:
                life -= 1
                card = next_card
                print(f"{GREEN}{life} ♥ left{RESET}")
                continue
            elif next_card == card:
                score += 1
                continue
            else:
                print(f"\n{RED}Game over{RESET}")
                print(f"{YELLOW}Score: {score}{RESET}")
                print(f"Game restarted")
                print(f"\n{BLUE}Type (Quit) to exit or press any key to play again.{RESET}")
                game()

        if guess == "l":
            if score == 52:
                print("\nNo card left")
                print(f"{YELLOW}Final Score: {score}{RESET}")
                break
            elif next_card <= card:
                card = next_card
                score += 1
                continue
            elif life > 0:
                life -= 1
                card = next_card
                print(f"{GREEN}{life} ♥ left{RESET}")
                continue
            elif next_card == card:
                score += 1
                continue
            else:
                print(f"\n{RED}Game over{RESET}")
                print(f"{YELLOW}Score: {score}{RESET}")
                print(f"Game restarted")
                print(f"\n{BLUE}Type (Quit) to exit or press R to play again.{RESET}")
                game()
game()

