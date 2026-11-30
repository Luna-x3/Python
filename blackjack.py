import random

def game():
    balance = 100
    def win():
        nonlocal balance
        print("You win!")
        balance = balance + bet
        print("New balance is:", balance)
        print("-" * 20)

    def lose():
        nonlocal balance
        print("You lose!")
        balance = balance - bet
        print("New balance is:", balance)
        print("-" * 20)

    while balance > 0:
        play = input("\nPress enter to play (type q to close): ")
        if play == 'q':
            break

        bet = int(input("Enter betting amount: "))
        if bet > balance:
            print("Not enough money!")
            input("Press enter to continue")
            continue

        dealer_1st = random.randint(1,11)
        dealer_2nd = random.randint(1,10)
        dealer = dealer_1st + dealer_2nd
        dealer_new = dealer
        
        if dealer == 21:
            print("Dealer Blackjack!")
            lose()
            continue
        if dealer < 16:
            dealer_3rd = random.randint(1,11)
            if dealer_3rd == 11:
                dealer_4th = 1
                dealer_new = dealer + dealer_4th
            else:
                dealer_new = dealer + dealer_3rd
            if dealer_new == 21:
                lose()
                continue

        player_1st = random.randint(1,11)
        player_2nd = random.randint(1,10)
        player = player_1st + player_2nd
        if player == 21:
            win()
            continue
            
        print(player)
        hit_stand = input("Hit or Stand: ")
        if hit_stand == "Hit" or "hit":
            player_3rd = random.randint(1,11)
            if player_3rd == 11:
                player_4th = 1
                player_new = player + player_4th
            else:
                player_new = player + player_3rd
            if player_new > 21:
                lose()
                continue
            if player_new == 21:
                win()
                continue
            if player_new > dealer_new:
                win()
                continue
            if player_new < dealer_new:
                lose()
                continue

        if player > dealer_new:
            win()
        if player < dealer_new:
            lose()
game()

