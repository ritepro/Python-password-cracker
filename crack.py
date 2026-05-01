from string import ascii_letters, digits, punctuation
import itertools

password = input("enter a password with 4 charachters: ")
chars = ascii_letters + digits + punctuation
found = False
for attempt in itertools.product(chars, repeat=4):
    guess = ''.join(attempt)
    if guess == password:
        print(f"password is {guess}")
        found = True
        break
if not found:
    print("not found")
