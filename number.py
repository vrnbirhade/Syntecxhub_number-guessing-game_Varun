import random

print("====================================")
print("      NUMBER GUESSING GAME")
print("====================================")

# Generate a random number
num = random.randint(1, 100)

print("I have selected a number between 1 and 100.")
print("Try to guess the number!")

turns = 0

while True:
    guess = int(input("\nEnter your guessed number: "))
    turns += 1

    if guess == num:
        print("\nCongratulations!")
        print("You guessed the correct number:", num)
        print("Total number of turns taken:", turns)
        break

    elif guess < num:
        print("Your guess is too small.")
        print("Please enter a bigger number.")

    else:
        print("Your guess is too large.")
        print("Please enter a smaller number.")

    # Give extra hints  
    difference = abs(num - guess)

    if difference <= 5:
        print("Hint: Very close!")
    elif difference <= 10:
        print("Hint: Close!")
    elif difference <= 20:
        print("Hint: Not too far.")
    else:
        print("Hint: Far away from the correct number.")

print("\nThank you for playing!")