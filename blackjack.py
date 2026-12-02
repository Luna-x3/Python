import json
import random
import os
import time

SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blackjack_save.json")


def load_balance():
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as save_file:
            save_data = json.load(save_file)
    except FileNotFoundError:
        return 100

    balance = save_data.get("balance") if isinstance(save_data, dict) else None
    if type(balance) is not int or balance < 0:
        raise ValueError(f"Invalid balance in save file: {SAVE_FILE}")
    return balance


def save_balance(balance):
    with open(SAVE_FILE, "w", encoding="utf-8") as save_file:
        json.dump({"balance": balance}, save_file)


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def game():
    def gamemenu():
        nonlocal balance
        clear()
        print("=" * 20)
        print("Balance is", balance)
        print("=" * 30)
        print("1. Continue")
        print("2. New game")
        print("3. Quit")
        print("=" * 30)
        choice = input("Enter choice (1-3): ").strip()
        if choice == "1":
            clear()
            return "play"
        elif choice == "2":
            balance = 100
            save_balance(balance)
            clear()
            return "play"
        elif choice == "3":
            clear()
            return "quit"
        else:
            input("Invalid choice (press Enter to try again)")
            return gamemenu()

    def win():
        nonlocal balance
        print("Dealer total was:", dealer_new)
        print("You win!")
        balance = balance + bet
        save_balance(balance)
        print("New balance is:", balance)
        print("-" * 20)
        time.sleep(3)

    def lose():
        nonlocal balance
        print("Dealer total was:", dealer_new)
        print("You lose!")
        balance = balance - bet
        save_balance(balance)
        print("New balance is:", balance)
        print("-" * 20)
        time.sleep(3)

    def winlogic(player_total, dealer_total):
        if player_total == 21:
            win()
        elif player_total > dealer_total:
            win()
        else:
            lose()

    def hitloop(player_total):
        while True:
            player_card = random.randint(1, 11)
            if player_card == 11:
                player_card = 1
            player_total += player_card
            print("You drew:", player_card)
            print("Your total is:", player_total)
            if player_total > 21:
                print("Bust!")
                lose()
                return None

            hit_choice = input("Wanna hit again? ").strip().lower()
            if hit_choice != "yes":
                return player_total

    balance = load_balance()
    while True:
        if balance <= 0:
            print("You broke the bank! Try again?")
            try_again = input("Yes or no? ").strip().lower()
            if try_again == "yes":
                balance = 100
                save_balance(balance)
            else:
                time.sleep(3)
                clear()
                break

        if gamemenu() == "quit":
            break

        print("Current balance is", balance)
        bet = int(input("Enter betting amount: "))
        if bet > balance:
            print("Not enough money!")
            input("Press enter to continue")
            continue
        if bet <= 0:
            print("Invalid bet")
            print("-" * 20)
            time.sleep(3)
            continue

        dealer_1st = random.randint(1, 11)
        dealer_2nd = random.randint(1, 10)
        dealer = dealer_1st + dealer_2nd
        dealer_new = dealer
        
        if dealer == 21:
            print("Dealer Blackjack!")
            lose()
            continue
        if dealer < 16:
            dealer_3rd = random.randint(1, 11)
            if dealer_3rd == 11:
                dealer_4th = 1
                dealer_new = dealer + dealer_4th
            else:
                dealer_new = dealer + dealer_3rd
            if dealer_new == 21:
                print("Dealer got 21!")
                lose()
                continue

        player_1st = random.randint(1, 11)
        player_2nd = random.randint(1, 10)
        player = player_1st + player_2nd
        if player == 21:
            print("Blackjack!")
            win()
            continue
            
        print("Your total is:", player)
        hit_stand = input("Hit or Stand: ").strip().lower()
        if hit_stand == "hit":
            player_card = random.randint(1, 11)
            player_total = player + player_card
            player_new = hitloop(player)
            if player_new is not None:
                winlogic(player_new, dealer_new)
        elif hit_stand == "stand":
            winlogic(player, dealer_new)
            

if __name__ == "__main__":
    game()
