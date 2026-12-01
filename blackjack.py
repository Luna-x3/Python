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
        print("Start a new game?")
        print("1. New game")
        print("2. Quit")
        print("=" * 30)
        choice = input("Enter choice (1-2): ").strip()
        if choice == "1":
            clear()
            return "play"
        elif choice == "2":
            clear()
            return "quit"
        else:
            input("Invalid choice (press Enter to try again)")
            return gamemenu()

    def win():
        nonlocal balance
        print("You win!")
        balance = balance + bet
        print("New balance is:", balance)
        print("-" * 20)
        time.sleep(3)

    def lose():
        nonlocal balance
        print("You lose!")
        balance = balance - bet
        print("New balance is:", balance)
        print("-" * 20)
        time.sleep(3)

    balance = 100
    while True:
        if balance <= 0:
            print("You broke the bank! Try again?")
            try_again = input("Yes or no? ").strip().lower()
            if try_again == "yes":
                balance = 100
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
            player_3rd = random.randint(1, 11)
            if player_3rd == 11:
                player_4th = 1
                player_new = player + player_4th
            else:
                player_new = player + player_3rd
            print("Your new total is:", player_new)
            if player_new > 21:
                print("Bust!")
                lose()
            elif player_new == 21 or player_new > dealer_new or dealer_new > 21:
                win()
            else:
                lose()
        else:
            if dealer_new > 21 or player > dealer_new:
                win()
            else:
                lose()

game()
