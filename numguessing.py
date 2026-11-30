
import random

def game():
    balance = 100
    while balance > 0:
        play = input("Press Enter to play (or type 'q' to quit): ")
        if play == 'q':
            break

        x = random.randint(1, 10)
        bet = int(input("Input betting amount: "))
        if bet > balance:
            print("Too big!")
            input("Press enter to continue...")
            game()
            
        player_guess = int(input("Enter your guess 1- 10: "))
        if player_guess > 10:
            print("Out of range")
        if player_guess == x:
            print("You win!")
            balance += bet
        else:
            print("You lose!")
            balance -= bet

        print("Number was", x)
        print("Balance is now", balance)
        print("Bet was", bet)
        print("-" * 20)
game()
