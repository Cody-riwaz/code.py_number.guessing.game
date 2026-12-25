# NUMBER GUESSING GAME.

import random 
secret_number = random.randint(1, 30)
attempts = 0

while attempts < 5:
    number = int(input("enter any number: "))
    if number < 1 or number > 30:
        print("please enter the number between 1 and 30")
        continue
    attempts = attempts + 1
    if number == secret_number:
        print("congratulation!")
        break
    elif number > secret_number:
        print("too high!")
    else:
        print("too low!")
if number != secret_number:
        print("game over!")
        print("the secret_number was", secret_number)