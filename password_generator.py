import random

print('Hey, welcome to complex password generator system....')
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = lowercase_letters.upper()
numbers = '0123456789'
special_chars = '@!#*_'
password_scope = lowercase_letters+uppercase_letters+numbers+special_chars
password = ''

password_length = int(input("Enter the password's length: "))
for p in range(password_length):
    p = random.choice(password_scope)
    password += p

print(f"hey sir, this is your password '{password}', try not to forget it :)")