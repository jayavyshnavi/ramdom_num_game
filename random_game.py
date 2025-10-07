import random
player1 = random.randint(1, 100)
while True:
    try:
        player2 = int(input("Guess the number: "))
        if player2 > 100 or player2 < 1:
            print("Enter a valid number between 1 and 100.")
        elif player1 == player2:
            print("You won!")
            break  # Exit the loop when guessed correctly
        elif player2 > player1:
            print("Your number is too high.")
        elif player2 < player1:
            print("Your number is too low.")
    except ValueError:
        print("Please enter a valid number.")
