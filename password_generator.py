import secrets
import string
import random


def generate_password(min_len, numbers=True, special_chars=True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    characters = list(letters)
    password = []

    if numbers:
        password.append(secrets.choice(digits))
        characters.extend(digits)

    if special_chars:
        password.append(secrets.choice(special))
        characters.extend(special)

    while len(password) < min_len:
        password.append(secrets.choice(characters))

    random.shuffle(password)

    return ''.join(password)


def main():
    min_len = int(input("Enter the minimum length: "))
    has_number = input("Include numbers? (y/n): ").lower() == "y"
    has_special = input("Include special characters? (y/n): ").lower() == "y"

    password = generate_password(min_len, has_number, has_special)

    print(f"\nGenerated password: {password}")


if __name__ == "__main__":
    main()
