"""
LESSON 3: FUNCTIONS
===================

Functions are reusable blocks of code that perform specific tasks.
Think of them as mini-programs within your program!

Why use functions?
- Avoid repeating code
- Organize your program
- Make code easier to test and debug
- Reuse code across projects
"""

# 1. BASIC FUNCTION (No parameters, no return value)
print("--- BASIC FUNCTIONS ---")

def greet():
    """This function prints a greeting"""
    print("Hello, welcome to Python!")

# Call the function
greet()
greet()  # You can call it multiple times!

# 2. FUNCTIONS WITH PARAMETERS
print("\n--- FUNCTIONS WITH PARAMETERS ---")

def greet_person(name):
    """Greet a specific person"""
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# Multiple parameters
def add_numbers(a, b):
    """Add two numbers and print result"""
    result = a + b
    print(f"{a} + {b} = {result}")

add_numbers(5, 3)
add_numbers(10, 20)

# 3. FUNCTIONS THAT RETURN VALUES
print("\n--- RETURN VALUES ---")

def multiply(x, y):
    """Multiply two numbers and return the result"""
    return x * y

# The function returns a value we can use
result = multiply(4, 7)
print("4 × 7 =", result)

# You can use the result in expressions
total = multiply(3, 5) + multiply(2, 4)
print("(3×5) + (2×4) =", total)

# 4. DEFAULT PARAMETERS
print("\n--- DEFAULT PARAMETERS ---")

def power(base, exponent=2):
    """Raise base to the power of exponent (default: 2)"""
    return base ** exponent

print("5² =", power(5))           # Uses default exponent of 2
print("2³ =", power(2, 3))         # Override default with 3
print("10⁴ =", power(10, 4))       # Override default with 4

# 5. FUNCTIONS WITH MULTIPLE RETURN VALUES
print("\n--- MULTIPLE RETURN VALUES ---")

def get_stats(numbers):
    """Return min, max, and average of a list"""
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)
    return minimum, maximum, average

# Unpack the returned values
min_val, max_val, avg_val = get_stats([10, 20, 30, 40, 50])
print(f"Min: {min_val}, Max: {max_val}, Average: {avg_val}")

# 6. SCOPE (Where variables exist)
print("\n--- VARIABLE SCOPE ---")

global_var = "I'm global"

def scope_demo():
    local_var = "I'm local"
    print("Inside function:", global_var)  # Can access global
    print("Inside function:", local_var)   # Can access local

scope_demo()
print("Outside function:", global_var)     # Can access global
# print(local_var)  # This would cause an error! local_var doesn't exist here

# 7. REAL-WORLD EXAMPLES
print("\n--- REAL-WORLD EXAMPLES ---")

def calculate_area(length, width):
    """Calculate area of a rectangle"""
    return length * width

def is_even(number):
    """Check if a number is even"""
    return number % 2 == 0

def format_currency(amount):
    """Format a number as currency"""
    return f"${amount:.2f}"

# Using the functions
room_area = calculate_area(12, 10)
print(f"Room area: {room_area} sq ft")

for num in [2, 7, 10, 15]:
    if is_even(num):
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

price = 19.5
print("Price:", format_currency(price))

# 8. FUNCTIONS CALLING OTHER FUNCTIONS
print("\n--- FUNCTIONS CALLING FUNCTIONS ---")

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def temperature_report(celsius):
    """Print temperature in both Celsius and Fahrenheit"""
    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"{celsius}°C = {fahrenheit}°F")

temperature_report(0)
temperature_report(100)
temperature_report(25)

# 9. DOCSTRINGS (Documenting your functions)
print("\n--- FUNCTION DOCUMENTATION ---")

def complex_function(param1, param2):
    """
    This is a docstring - it explains what the function does.

    Parameters:
    param1 (int): The first parameter
    param2 (str): The second parameter

    Returns:
    str: A formatted string combining both parameters
    """
    return f"{param1}: {param2}"

# Access the docstring
print(complex_function.__doc__)

"""
EXERCISES:
----------
1. Create a function that takes a name and age, and returns a greeting message
2. Write a function to check if a number is prime
3. Create a function that converts miles to kilometers (1 mile = 1.60934 km)
4. Write a function that takes a list of numbers and returns only the even ones

Uncomment and complete:
"""

# Exercise 1: Greeting function
# def create_greeting(name, age):
#     return f"Hi {name}, you are {age} years old!"
#
# print(create_greeting("Alice", 25))

# Exercise 2: Prime number checker
# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
#
# print("Is 17 prime?", is_prime(17))
# print("Is 20 prime?", is_prime(20))

# Exercise 3: Miles to kilometers
# def miles_to_km(miles):
#     return miles * 1.60934
#
# print("10 miles =", miles_to_km(10), "km")

# Exercise 4: Filter even numbers
# def get_even_numbers(numbers):
#     evens = []
#     for num in numbers:
#         if num % 2 == 0:
#             evens.append(num)
#     return evens
#
# print("Even numbers:", get_even_numbers([1, 2, 3, 4, 5, 6, 7, 8]))

print("\n" + "="*50)
print("Amazing! You now understand functions!")
print("Run this file with: python lesson3_functions.py")
print("="*50)
