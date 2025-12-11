"""
LESSON 2: CONTROL FLOW
======================

Now that you know about variables, let's learn how to make decisions
and repeat actions in your code!
"""

# 1. IF STATEMENTS (Making Decisions)
print("--- IF STATEMENTS ---")

age = 18

if age >= 18:
    print("You are an adult!")
else:
    print("You are a minor")

# Multiple conditions with elif (else if)
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# 2. COMPARISON OPERATORS
print("\n--- COMPARISON OPERATORS ---")
x = 10
y = 20

print("x == y (equal):", x == y)           # False
print("x != y (not equal):", x != y)        # True
print("x < y (less than):", x < y)          # True
print("x > y (greater than):", x > y)       # False
print("x <= y (less or equal):", x <= y)    # True
print("x >= y (greater or equal):", x >= y) # False

# 3. LOGICAL OPERATORS (Combining Conditions)
print("\n--- LOGICAL OPERATORS ---")
is_sunny = True
is_warm = True
is_raining = False

if is_sunny and is_warm:
    print("Perfect day for a picnic!")

if is_raining or is_sunny:
    print("Either raining or sunny")

if not is_raining:
    print("No rain today!")

# 4. FOR LOOPS (Repeat a Specific Number of Times)
print("\n--- FOR LOOPS ---")

# Loop through numbers 0 to 4
for i in range(5):
    print("Count:", i)

print()

# Loop through a list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print("I like", fruit)

# 5. WHILE LOOPS (Repeat While a Condition is True)
print("\n--- WHILE LOOPS ---")

countdown = 5
while countdown > 0:
    print("Countdown:", countdown)
    countdown = countdown - 1
print("Blast off!")

# 6. BREAK AND CONTINUE
print("\n--- BREAK AND CONTINUE ---")

# Break: Exit the loop early
for i in range(10):
    if i == 5:
        print("Breaking at 5")
        break
    print(i)

print()

# Continue: Skip to next iteration
for i in range(5):
    if i == 2:
        print("Skipping 2")
        continue
    print(i)

"""
REAL-WORLD EXAMPLE: Password Checker
"""
print("\n--- PASSWORD CHECKER EXAMPLE ---")

password = "python123"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    # In real code, you'd use input() to ask the user
    # For demo, we'll simulate one wrong and one right attempt
    if attempts == 0:
        user_input = "wrong"
    else:
        user_input = "python123"

    if user_input == password:
        print("Access granted!")
        break
    else:
        attempts += 1
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"Wrong password. {remaining} attempts remaining")
        else:
            print("Account locked!")

"""
EXERCISES:
----------
1. Write an if statement that checks if a number is positive, negative, or zero
2. Create a for loop that prints even numbers from 0 to 10
3. Write a while loop that counts from 1 to 5
4. Use a for loop with break to find the first number divisible by 7 in range(1, 50)

Uncomment and complete:
"""

# Exercise 1: Positive, negative, or zero
# number = -5
# if number > 0:
#     print("Positive")
# elif number < 0:
#     print("Negative")
# else:
#     print("Zero")

# Exercise 2: Even numbers
# for i in range(11):
#     if i % 2 == 0:
#         print(i)

# Exercise 3: Count from 1 to 5
# counter = 1
# while counter <= 5:
#     print(counter)
#     counter += 1

# Exercise 4: First number divisible by 7
# for num in range(1, 50):
#     if num % 7 == 0:
#         print("First number divisible by 7:", num)
#         break

print("\n" + "="*50)
print("Excellent! You've learned control flow!")
print("Run this file with: python lesson2_control_flow.py")
print("="*50)
