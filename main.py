"""
main.py: druhý projekt do Engeto Online Python Akademie

author: Daniel Jordán
email: danieljordan445@gmail.com
"""
import random

def generate_secret_number():
    """Vytvori tajne 4mistne cislo s unikatnimi cislicemi, nezacina 0"""
    digits = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    secret = []
    
    # Prvni cislice
    first_digit = random.choice(digits)
    secret.append(first_digit)
    digits.remove(first_digit)
    digits.append(0)  # Pridame 0 pro dalsi pozice
    
    # Dalsi tri cislice
    for i in range(3):
        next_digit = random.choice(digits)
        secret.append(next_digit)
        digits.remove(next_digit)
    
    # Prevedeme na string
    secret_string = ""
    for digit in secret:
        secret_string = secret_string + str(digit)
    
    return secret_string

def check_input(user_input):
    """Zkontroluje zda je vstup spravny"""
    # Kontrola delky
    if len(user_input) != 4:
        return False
    
    # Kontrola cislic
    for char in user_input:
        if char not in "0123456789":
            return False
    
    # Kontrola zda nezacina nulou
    if user_input[0] == "0":
        return False
    
    # Kontrola duplicit
    for i in range(4):
        for j in range(i + 1, 4):
            if user_input[i] == user_input[j]:
                return False
    
    return True

def count_bulls_cows(secret, guess):
    """Spocita bulls a cows"""
    bulls = 0
    cows = 0
    
    # Spocitame bulls
    for i in range(4):
        if secret[i] == guess[i]:
            bulls = bulls + 1
    
    # Spocitame cows
    for i in range(4):
        for j in range(4):
            if guess[i] == secret[j] and i != j:
                cows = cows + 1
    
    return bulls, cows

def print_line():
    """Vypise caru"""
    print("-----------------------------------------------")

# Hlavni program
print("Hi there!")
print_line()
print("I've generated a random 4 digit number for you.")
print("Let's play a bulls and cows game.")
print_line()
print("Enter a number:")
print_line()

secret_number = generate_secret_number()
guesses = 0

while True:
    user_guess = input(">>> ")
    
    # Kontrola vstupu
    if not check_input(user_guess):
        print("Zadej prosim platne 4mistne cislo (bez duplicit, nezacina 0)")
        print_line()
        continue
    
    guesses = guesses + 1
    
    # Kontrola zda je spravne
    if user_guess == secret_number:
        print("Correct, you've guessed the right number")
        print("in " + str(guesses) + " guesses!")
        print_line()
        print("That's amazing!")
        break
    
    # Spocitame bulls a cows
    bulls, cows = count_bulls_cows(secret_number, user_guess)
    
    # Vypiseme vysledek
    if bulls == 1:
        bull_text = "bull"
    else:
        bull_text = "bulls"
    
    if cows == 1:
        cow_text = "cow"
    else:
        cow_text = "cows"
    
    print(str(bulls) + " " + bull_text + ", " + str(cows) + " " + cow_text)
    print_line()