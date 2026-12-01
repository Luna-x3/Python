import random
import os
import time

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def game():
    def gamemenu():
        clear()
        print("=" * 20)
        print("Balance is", balance)
        print("=" * 30)
        print("Select what range to play in")
        print("=" * 30)
        print("1. 1-10")
        print("2. 1-20")
        print("3. Quit")
        print("=" * 30)
        menu_select = input("Enter choice (1-3): ").strip()

        if menu_select == "1":
            clear()
            return 10
        elif menu_select == "2":
            clear()
            return 20
        elif menu_select == "3":
            clear()
            return "quit"
        else:
            input("Invalid choice (press enter to try again)")
            return gamemenu()

    balance = 100
    while True:
        if balance <= 0:
            print("You broke the bank! Try again?")
            try_again = input("Yes or no? ").strip().lower()
            if try_again == "yes":
                balance = 100
            else:
                time.sleep(2)
                clear()
                break

        max_num = gamemenu()
        if max_num == "quit":
            break

        while balance > 0:
            clear()
            x = random.randint(1, max_num)
            print("Current balance is", balance)
            bet = int(input("Input betting amount: "))
            if bet > balance:
                print("Too big!")
                input("Press enter to continue...")
                continue
            if bet <= 0:
                print("Invalid bet!")
                time.sleep(2)
                break
                
            player_guess = int(input(f"Enter your guess 1-{max_num}: "))
            if player_guess > max_num:
                print("Out of range")
            if player_guess < 0:
                print("That's a negative! Try again.")
                time.sleep(2)
                continue
            if player_guess == x:
                print("-" * 20)
                print("You win!")
                print("-" * 20)
                balance = bet + balance
                time.sleep(1)
            else:
                print("-" * 20)
                print("You lose!")
                print("-" * 20)
                balance = balance - bet
                time.sleep(1)

            print("Number was", x)
            print("Balance is now", balance)
            print("Bet was", bet)
            print("-" * 20)
            time.sleep(2)
            break

game()
