# guarantee required categories up front (e.g., at least one digit, one special),
# then fill the rest randomly,
# then shuffle.

import secrets #designed for cryptographic use
import string
import random

def generate_password(min_len, numbers=True, special_chars=True):
    letters = string.ascii_letters #lower and upper case letters
    digits = string.digits
    special = string.punctuation

    characters = list(letters)
    pwd = []

    if numbers:
        pwd.append(secrets.choice(digits))
        characters.extend(digits)

    if special_chars:
        pwd.append(secrets.choice(special))
        characters.extend(special)

    while len(pwd) < min_len:
        pwd.append(secrets.choice(characters))

    random.shuffle(pwd) #shuffle to avoid prediction

    return ''.join(pwd)


min_len = int(input('Enter the minimum length: '))
has_number = input('Do you want to have numbers? (y/n): ').lower() == 'y'
has_special = input('Do you want to have special characters? (y/n): ').lower() == 'y'
pwd = generate_password(min_len, has_number, has_special)
print(f'The generated password is {pwd}')