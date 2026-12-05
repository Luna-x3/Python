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
        print("=" * 30)
        print("Balance is", balance)
        print("=" * 30)
        print("1. Continue")
        print("2. New game")
        print("3. How to play")
        print("4. Quit")
        print("=" * 30)
        choice = input("Enter choice (1-4): ").strip()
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
            return "rules"
        elif choice == "4":
            clear()
            return "quit"
        else:
            input("Invalid choice (press Enter to try again)")
            return gamemenu()

    def win():
        nonlocal balance
        print("-" * 20)
        print("Dealer total was:", dealer_new)
        print("You win!")
        balance = balance + bet
        save_balance(balance)
        print("New balance is:", balance)
        print("-" * 20)
        time.sleep(3)

    def lose():
        nonlocal balance
        print("-" * 20)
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
        hit_count = 1
        while True:
            clear()
            hit_count += 1
            print("You've hit:", hit_count, "times")
            player_card = random.randint(1, 11)
            if player_card == 11:
                player_card = 1
            player_total += player_card
            print("You drew:", player_card)
            print("Your total is:", player_total)
            if player_total == 21:
                print("BlackJack!")
                win()
                return None
            if player_total > 21:
                print("Bust!")
                lose()
                return None
            if hit_count == 5:
                print("You pulled 5 cards without busting!")
                win()
                return None
            
            hit_choice = input("Hit or stand: ").strip().lower()
            if hit_choice != "hit":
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
        menu_choice = gamemenu()
        if menu_choice == "rules":
            print("=" * 69)
            print("This is Blackjack! Also known as 21.")
            print("The goal is to get as close to 21 as you can without going over.")
            print("This is my own kinda badly coded version. At any places that say 'Hit or stand' you have to type 'hit' or 'stand'.")
            print("These are NOT CASE SENSITIVE! So you can do 'Hit' or 'Stand'.")
            print("I hope you have fun! Thank you for downloading and playing my game!")
            print("=" * 69)
            input("Press enter to continue")
            continue

        if menu_choice == "quit":
            break

        print("Current balance is", balance)
        try:
            bet = int(input("Enter betting amount: "))
        except ValueError:
            print("=" * 40)
            print("Invalid bet! Please enter a whole number.")
            print("=" * 40)
            time.sleep(2)
            continue

        if bet > balance:
            print("Not enough money!")
            input("Press enter to continue")
            continue
        if bet <= 0:
            print("Invalid bet")
            print("-" * 20)
            time.sleep(2)
            continue

        dealer_1st = random.randint(1, 11)
        dealer_2nd = random.randint(1, 10)
        dealer = dealer_1st + dealer_2nd
        dealer_new = dealer

        player_1st = random.randint(1, 11)
        player_2nd = random.randint(1, 10)
        player = player_1st + player_2nd
        
        if dealer == 21:
            print("Dealer Blackjack!")
            lose()
            continue

        if player == 21:
            print("Blackjack!")
            win()
            continue
            
        print("Your total is:", player)
        hit_stand = input("Hit or stand: ").strip().lower()
        if hit_stand == "hit":
            player_new = hitloop(player)
            if player_new is None:
                continue
        elif hit_stand == "stand":
            player_new = player
        else:
            player_new = player

        dealer_cards = 2
        dealer_done = False
        while dealer_new < 16 and dealer_cards < 5:
            dealer_next = random.randint(1, 11)
            if dealer_next == 11:
                dealer_next = 1
            dealer_new += dealer_next
            dealer_cards += 1
            if dealer_new == 21:
                print("Dealer BlackJack!")
                lose()
                dealer_done = True
                break
            if dealer_new > 21:
                print("Dealer busted!")
                win()
                dealer_done = True
                break
            if dealer_cards == 5 and dealer_new <= 21:
                print("Dealer pulled 5 cards without busting!")
                lose()
                dealer_done = True
                break

        if not dealer_done:
            winlogic(player_new, dealer_new)
            

if __name__ == "__main__":
    game()
