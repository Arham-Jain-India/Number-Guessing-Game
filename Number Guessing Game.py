import random
print("================================")
print("  WELCOME TO THE GUESSING GAME ")
print("================================")
print("I am thinking of a number between 1 and 100.")

secret_number = random.randint(1, 100)
guesses = 0
game_over = False

while game_over == False:
    guess = int(input("Enter your guess: "))
    guesses += 1

    if guess < secret_number:
        print("Too LOW! Try a higher number.")
    elif guess > secret_number:
        print("Too HIGH! Try a lower number.")
    else:
        print("")
        print("🎉 CORRECT! The number was", secret_number)
        game_over = True

print("You guessed it in", guesses, "tries!")

if guesses == 1:
    print("🥇 AMAZING — You guessed it on the first try and are the champion!")
elif guesses <= 7:
    print("🏆 AMAZING — Guessing Prodigy!")
elif guesses <= 15:
    print("⭐ Great job!")
elif guesses <= 30:
    print("👍 Good effort!")
else:
    print("👍 Well done for not giving up!")
print("================================")
