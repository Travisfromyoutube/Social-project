"""
LESSON 1: VARIABLES AND DATA TYPES
===================================

Welcome to programming! Let's start with the basics.

What is a Variable?
-------------------
A variable is like a labeled box where you store information.
Think of it as giving a name to a piece of data.
"""

# 1. STRINGS (Text)
# Strings are text wrapped in quotes
name = "Alice"
greeting = 'Hello, World!'

print("--- STRINGS ---")
print(name)
print(greeting)
print("You can combine strings:", name + " says " + greeting)

# 2. NUMBERS
# Integers (whole numbers)
age = 25
score = 100

# Floats (decimal numbers)
price = 19.99
temperature = 98.6

print("\n--- NUMBERS ---")
print("Age:", age)
print("Price:", price)
print("You can do math:", score + 50)
print("Division:", price / 2)
print("Multiplication:", age * 2)

# 3. BOOLEANS (True/False)
is_learning = True
is_tired = False

print("\n--- BOOLEANS ---")
print("Am I learning?", is_learning)
print("Am I tired?", is_tired)

# 4. CHECKING TYPES
print("\n--- DATA TYPES ---")
print("Type of 'Alice':", type(name))
print("Type of 25:", type(age))
print("Type of 19.99:", type(price))
print("Type of True:", type(is_learning))

# 5. CONVERTING TYPES
print("\n--- TYPE CONVERSION ---")
number_as_string = "42"
actual_number = int(number_as_string)
print("String '42' + 8 would crash, but int('42') + 8 =", actual_number + 8)

age_as_string = str(age)
print("I am " + age_as_string + " years old")

"""
EXERCISES FOR YOU:
------------------
Try modifying the code above! Here are some challenges:

1. Create a variable with your own name and print it
2. Create two numbers and print their sum
3. Create a variable for your favorite color and print a sentence using it
4. Try converting a decimal number to an integer using int()

Uncomment the lines below and fill in your answers:
"""

# Exercise 1: Your name
# my_name = ""
# print("My name is", my_name)

# Exercise 2: Add two numbers
# num1 = 0
# num2 = 0
# print("The sum is:", num1 + num2)

# Exercise 3: Favorite color
# favorite_color = ""
# print("My favorite color is " + favorite_color)

# Exercise 4: Convert float to int
# decimal_number = 7.8
# whole_number = int(decimal_number)
# print("7.8 as an integer is:", whole_number)

print("\n" + "="*50)
print("Great job completing Lesson 1!")
print("Run this file with: python lesson1_variables.py")
print("="*50)
