print("Welcome to the Coin Guessing Game!")
import random
random_number = random.random()

randint_number = random.randint(0,1)

choose = int(input("Choose a method to toss the coin:\n1. Using random.random()\n2. Using random.randint()\nEnter your choice (1 or 2):"))
if choose == 1:
    use_guess = input("Enter your Guess (Heads or Tails):").lower()
    if random_number>= 0.5 :
        Computer_selection = "heads"
    else:
        Computer_selection = "tails"
    if use_guess == Computer_selection:
        print("Your choice is correct. ")
    else:
        print(f"Sorry, you lost!\nThe computer's coin toss result was: {Computer_selection} ")

elif choose == 2:
    use_guess = input("Enter your Guess (Heads or Tails):").lower()
    if randint_number == 0:
        Computer_selection = "heads"
    else:
        Computer_selection = "tails"
    if use_guess == Computer_selection:
        print("Your choice is correct. ")
    else:
        print(f"Sorry, you lost!\nThe computer's coin toss result was: {Computer_selection} ")
else:
    print("Invatid choice. Please select either 1 or 2.\nEnter your Guess (Heads or Tails):")
