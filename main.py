#Write a Python Program to create a Guess the number game.
# You can use different modules and functions to create this game. 
# Every time the user guesses wrong, drop a hint. 
# You can drop additional hints as well.

import random
running = True

a = (random.randint(1,10))
while running :
    b = int(input("pick a random number from one to ten"))
    if a ==b :
        print("you geussed the number correctly")
        running = False
    else :
        if b < a:
            print("the number is less than the number geussed")
        else :
            print("the number you have given is big")
