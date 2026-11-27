import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))

letter_picked=[]
symbol_picked=[]
number_picked=[]

for letter in range(nr_letters):
    chosen_letter = random.choice(letters)
    letter_picked.append(chosen_letter)

for num in range(nr_numbers):
    chosen_number=random.choice(numbers)
    number_picked.append(chosen_number)

for symb in range(nr_symbols):
    chosen_symbol = random.choice(symbols)
    symbol_picked.append(chosen_symbol)

print(f"Letters are : {letter_picked}")
print(f"Numbers are : {number_picked}")
print(f"Symbols are : {symbol_picked}")

password_list=letter_picked+number_picked+symbol_picked
random.shuffle(password_list)
password=''
for char in password_list:
    password+=char
print(f"Your Password is : {password}")




