#Converting Lists To Dictionaries

def convert(lst):
    newdictionary = {}
    for item in lst:
        newdictionary[item[0]] = item[1:]
    return newdictionary

names = [[1, 'Juno', '16']], [2, 'Parrot', '19'], [3, 'Wifies', '20'], [4, 'Pangi', '20'], [5, 'Zam', '21'], [6, 'Leo', '20']

print("\nOriginal List Of Lists: ")
print(names)
print("\nConverted Lists To A Dictionary: ")
print(convert(names))

#Number Guessing Game

import random
def game():
    print("Guess the number from between 1 to 100")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Your guess: "))
        attempts += 1

        if guess < number:
            print("Too low. Try again")
        elif guess > number:
            print("Too high. Try Again")
        else:
            print(f"You guessed it correct in {attempts} attempts")
            break

game()