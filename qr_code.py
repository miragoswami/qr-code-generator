@ -0,0 +1,40 @@
import random
easy_word = ["bhumi" , "nayana"  ,"mira" ,"jaya", "kashsish"]  ##list
medium_word = ["mystery" , "puzzle" , "shadow" , "forest"  "hunder"]
hard_word = ["phenomenon" , "paradox" , "mythology" , "astronomical"]
print("Welcome to the Password Guessing word Game")
print("choose a difficulty levels :Easy , Medium , Hard")

level = input("enter difficulty level : ").lower()

if level == "easy":
    secret = random.choice(easy_word)
if level == "medium":
    secret = random.choice(medium_word)
elif level == "hard":
    secret = random.choice(hard_word)
else :
    print("Invalid choice . Defaulting to easy level")
    secret = random.choice(easy_word)

attempts = 0
print("\n guess the secret password")


while True :
    guess = input("Enter your guess : ").lower()
    attempts += 1

    if guess == secret:
        print(f"Congratulations! You guessed the secret password in {attempts}")
        break

    hint = [ ]
    for i in range(len(secret)):
        ## len(guess) length of guessed word and i is current index
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i] ## Add that correctly guessed letter to the hint list
        else :
            hint += "_"
    print("Hint : " , hint)
print("GAME OVER")
