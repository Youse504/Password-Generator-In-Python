# Password Generator in Python

A command-line Python password generator that creates randomized passwords based on the user's chosen number of letters, numbers, and symbols.

The program uses Python's `random` module to select characters from different categories, combines them into a single list, shuffles their order, and generates the final password.

## Features
- Choose the number of letters in your password.
- Choose the number of numbers.
- Choose the number of symbols.
- Randomly selects characters from each category.
- Shuffles all selected characters to create a randomized password.

## Concepts Used
- Variables and data types
- Lists
- For loops
- User input (`input()`)
- Random selection (`random.choice()`)
- List methods (`append()` and `shuffle()`)
- String concatenation

## How to Run

1. Make sure Python is installed on your computer.
2. Clone this repository:
   ```bash
   git clone YOUR_REPOSITORY_LINK
   ```
3. Navigate to the project folder.
4. Run the Python file:
   ```bash
   python main.py
   ```

## Example

```text
Welcome to the PyPassword Generator!
How many letters would you like in your password?
5
How many numbers would you like?
3
How many symbols would you like?
2

Your Password is: aB7!k2#pQ4
```

## Author
Created as part of my Python learning journey.
