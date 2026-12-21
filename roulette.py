import json
import random
import os
import time

SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "roulette-save.json")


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
    os.system("cls" if os.name == "nt" else "clear")


def game():
    round_count = 0
    balance = load_balance()

    def game_menu():
        nonlocal round_count
        round_count += 1
        round_count -= 1
        nonlocal win_count
        nonlocal lose_count
        nonlocal balance
        clear()
        print("=" * 30)
        if round_count > 1:
            print("You've played", round_count, "rounds!")
            print("and you've won", win_count, "times")
            print("but you've lost", lose_count, "times")
            print("=" * 30)
        print("Balance is", balance)
        print("=" * 30)
        print("1. Continue")
        print("2. New game")
        print("3. How to play")
        print("4. Quit")
        print("=" * 30)
        choice = input("Choose option 1-4: ").strip()
        if choice == "1":
            clear()
            return "play"
        if choice == "2":
            clear()
            balance = 100
            save_balance(balance)
            return "play"
        if choice == "3":
            clear()
            return "rules"
        if choice == "4":
            clear()
            return "quit"
        else:
            input("Invalid choice! (Press enter to try again.)")
            return game_menu()
    win_count = 0
    def win(win_type):
        nonlocal win_count
        win_count += 1
        if win_type == "color and number":
            nonlocal balance
            print("You win!")
            balance = balance + bet
            save_balance(balance)
            print("New balance is:", balance)
            print("-" * 20)
            time.sleep(3)
        if win_type == "color":
            print("You win!")
            balance = balance + bet
            save_balance(balance)
            print("New balance is:", balance)
            print("-" * 20)
            time.sleep(3)
        if win_type == "number":
            print("You win!")
            balance = balance + bet
            save_balance(balance)
            print("New balance is:", balance)
            print("-" * 20)
            time.sleep(3)
    lose_count = 0
    def lose():
        nonlocal balance
        nonlocal lose_count
        lose_count += 1
        if num_bet_choice == "yes" or num_bet_choice == "y":
            print("The number was:",number)
            print("The color was:",color)
            print("You lose")
            balance = balance - bet
            save_balance(balance)
            print("New balance is:", balance)
            print("-" * 20)
            time.sleep(3)
        else:
            print("The color was:",color)
            print("You lose")
            balance = balance - bet
            save_balance(balance)
            print("New balance is:", balance)
            print("-" * 20)
            time.sleep(3)

    def win_logic(bet_choice_num, player_color, number, color):
        nonlocal bet
        if bet_choice_num is not None and player_color == color and bet_choice_num == number:
            win_type = "color and number"
            bet = bet * 35
            win(win_type)
        elif player_color == color:
            win_type = "color"
            win(win_type)
        elif bet_choice_num == number:
            win_type = "number"
            win(win_type)
        else:
            lose()

    while True:
        if balance <= 0:
            print("You broke the bank! Try again?")
            try_again = input("Yes or no? ").strip().lower()
            if try_again == "yes" or try_again == "y":
                time.sleep(3)
                clear()
                balance = 100
                save_balance(balance)
            else:
                time.sleep(3)
                clear()
                break

        menu_choice = game_menu()
        if menu_choice == "rules":
            clear()
            print("=" * 69)
            print("This is Roulette!")
            print("The goal is to get the exact number that the coded wheel lands on! I'm not gonna code a visual for the wheel")
            print("This is my own kinda badly coded version of European Roulette so please ignore any bugs")
            print("I hope you have fun playing and thank you for downloading my game!")
            print("=" * 69)
            input("Press enter to continue back to menu.")
            continue
        if menu_choice == "quit":
            clear()
            print("Thanks for playing!")
            time.sleep(3)
            break

        print("Current balance is", balance)
        try:
            bet = int(input("Enter betting amount: "))
        except ValueError:
            clear()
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

        number = random.randint(1, 37)
        if number == 37:
            number = 0
            color = "green"
        elif number in (1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35):
            color = "red"
        else:
            color = "black"

        clear()
        print("-" * 20)
        print("What color do you wanna bet on?")
        print("1. Green")
        print("2. Red")
        print("3. Black")
        print("4. Quit")
        print("-" * 20)
        bet_choice_color = input("Choose option 1-4: ").strip()
        if bet_choice_color == "1":
            clear()
            player_color = "green"
        elif bet_choice_color == "2":
            clear()
            player_color = "red"
        elif bet_choice_color == "3":
            clear()
            player_color = "black"
        elif bet_choice_color == "4":
            clear()
            print("Thanks for playing!")
            clear()
            break
        else:
            print("Invalid choice (sorry but you have to start from the beginning)")
            time.sleep(3)
            continue

        print("-" * 20)
        bet_choice_num = None
        num_bet_choice = input("Do you want to bet on a number? y/N ").strip().lower()
        if num_bet_choice == "yes" or num_bet_choice == "y":
            clear()
            print("-" * 20)
            print("Input the number you want to bet on.")
            try:
                bet_choice_num = int(input("Pick a number 0-36: "))
            except ValueError:
                input("Invalid input (Press enter to try again)")
            if bet_choice_num < 0 or bet_choice_num > 36:
                input("Invalid input (Press enter to try again)")
        elif num_bet_choice == "no" or num_bet_choice == "n":
            pass
        else:
            print("Invalid input try again")
            time.sleep(3)
            continue

        win_logic(bet_choice_num, player_color, number, color)

if __name__ == "__main__":
    game()
