"""
LESSON 4: DATA STRUCTURES
=========================

Data structures are ways to organize and store collections of data.
Python has several built-in data structures that are incredibly useful!
"""

# 1. LISTS (Ordered, mutable collections)
print("--- LISTS ---")

# Creating lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]  # Can mix types!

print("Fruits:", fruits)
print("Numbers:", numbers)

# Accessing elements (0-indexed)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])  # Negative index from end

# Modifying lists
fruits.append("grape")              # Add to end
print("After append:", fruits)

fruits.insert(1, "mango")           # Insert at position
print("After insert:", fruits)

fruits.remove("banana")             # Remove by value
print("After remove:", fruits)

popped = fruits.pop()               # Remove and return last item
print("Popped:", popped)
print("After pop:", fruits)

# List operations
print("Length:", len(fruits))
print("Is 'apple' in list?", "apple" in fruits)

# Slicing (getting portions)
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print("First 5:", numbers[0:5])
print("Last 3:", numbers[-3:])
print("Every other:", numbers[::2])

# 2. TUPLES (Ordered, immutable collections)
print("\n--- TUPLES ---")

# Tuples use parentheses instead of brackets
coordinates = (10, 20)
rgb_color = (255, 0, 128)

print("Coordinates:", coordinates)
print("X:", coordinates[0])
print("Y:", coordinates[1])

# Tuples are immutable - you can't change them!
# coordinates[0] = 15  # This would cause an error!

# Useful for returning multiple values from functions
def get_user():
    return ("Alice", 25, "alice@email.com")

name, age, email = get_user()  # Unpacking
print(f"User: {name}, Age: {age}, Email: {email}")

# 3. DICTIONARIES (Key-value pairs)
print("\n--- DICTIONARIES ---")

# Creating dictionaries
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York",
    "is_student": False
}

print("Person:", person)

# Accessing values
print("Name:", person["name"])
print("Age:", person["age"])

# Using .get() (safer - returns None if key doesn't exist)
print("Country:", person.get("country"))  # Returns None
print("Country:", person.get("country", "USA"))  # Default value

# Adding/modifying
person["email"] = "alice@email.com"  # Add new key
person["age"] = 26                    # Update existing key
print("Updated:", person)

# Removing
del person["is_student"]
print("After deletion:", person)

# Dictionary methods
print("Keys:", list(person.keys()))
print("Values:", list(person.values()))
print("Items:", list(person.items()))

# Looping through dictionaries
print("\nLooping through dictionary:")
for key, value in person.items():
    print(f"{key}: {value}")

# 4. SETS (Unordered collections of unique items)
print("\n--- SETS ---")

# Creating sets
numbers_set = {1, 2, 3, 4, 5}
fruits_set = {"apple", "banana", "orange"}

print("Numbers set:", numbers_set)

# Sets automatically remove duplicates
duplicates = {1, 2, 2, 3, 3, 3, 4}
print("Set from duplicates:", duplicates)  # {1, 2, 3, 4}

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Union (all items):", set1 | set2)
print("Intersection (common):", set1 & set2)
print("Difference (in set1, not set2):", set1 - set2)

# Adding/removing
fruits_set.add("grape")
print("After add:", fruits_set)

fruits_set.remove("banana")
print("After remove:", fruits_set)

# 5. LIST COMPREHENSIONS (Elegant way to create lists)
print("\n--- LIST COMPREHENSIONS ---")

# Traditional way
squares = []
for i in range(10):
    squares.append(i ** 2)
print("Squares (traditional):", squares)

# List comprehension (one line!)
squares = [i ** 2 for i in range(10)]
print("Squares (comprehension):", squares)

# With condition
evens = [i for i in range(20) if i % 2 == 0]
print("Even numbers:", evens)

# Transforming a list
fruits = ["apple", "banana", "orange"]
uppercase = [fruit.upper() for fruit in fruits]
print("Uppercase fruits:", uppercase)

# 6. NESTED DATA STRUCTURES
print("\n--- NESTED STRUCTURES ---")

# List of dictionaries (very common in real applications!)
users = [
    {"name": "Alice", "age": 25, "role": "developer"},
    {"name": "Bob", "age": 30, "role": "designer"},
    {"name": "Charlie", "age": 28, "role": "developer"}
]

print("All users:")
for user in users:
    print(f"- {user['name']}: {user['role']}, age {user['age']}")

# Find all developers
developers = [user["name"] for user in users if user["role"] == "developer"]
print("Developers:", developers)

# Dictionary of lists
inventory = {
    "fruits": ["apple", "banana", "orange"],
    "vegetables": ["carrot", "broccoli"],
    "dairy": ["milk", "cheese", "yogurt"]
}

print("\nInventory:")
for category, items in inventory.items():
    print(f"{category}: {', '.join(items)}")

# 7. COMMON PATTERNS AND TRICKS
print("\n--- COMMON PATTERNS ---")

# Checking if empty
empty_list = []
if empty_list:
    print("List has items")
else:
    print("List is empty")

# Counting items
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
from collections import Counter
counts = Counter(numbers)
print("Counts:", counts)

# Sorting
unsorted = [3, 1, 4, 1, 5, 9, 2, 6]
print("Sorted:", sorted(unsorted))
print("Reverse sorted:", sorted(unsorted, reverse=True))

# Zip (combine two lists)
names = ["Alice", "Bob", "Charlie"]
scores = [95, 87, 92]
combined = list(zip(names, scores))
print("Zipped:", combined)

for name, score in zip(names, scores):
    print(f"{name} scored {score}")

"""
REAL-WORLD EXAMPLE: Contact Book
"""
print("\n--- CONTACT BOOK EXAMPLE ---")

contacts = {}

def add_contact(name, phone, email):
    """Add a new contact"""
    contacts[name] = {
        "phone": phone,
        "email": email
    }

def get_contact(name):
    """Retrieve contact information"""
    return contacts.get(name, "Contact not found")

def list_all_contacts():
    """List all contacts"""
    for name, info in contacts.items():
        print(f"{name}: {info['phone']}, {info['email']}")

# Using the contact book
add_contact("Alice", "555-1234", "alice@email.com")
add_contact("Bob", "555-5678", "bob@email.com")
add_contact("Charlie", "555-9012", "charlie@email.com")

print("All contacts:")
list_all_contacts()

print("\nLooking up Alice:")
print(get_contact("Alice"))

"""
EXERCISES:
----------
1. Create a list of your favorite movies and add/remove items
2. Create a dictionary representing a book (title, author, year, pages)
3. Use a list comprehension to create a list of squares for odd numbers 1-20
4. Create a gradebook: dictionary where keys are student names and values are lists of grades

Uncomment and complete:
"""

# Exercise 1: Movie list
# movies = ["Inception", "The Matrix", "Interstellar"]
# movies.append("The Dark Knight")
# movies.remove("The Matrix")
# print("Movies:", movies)

# Exercise 2: Book dictionary
# book = {
#     "title": "Python Crash Course",
#     "author": "Eric Matthes",
#     "year": 2019,
#     "pages": 544
# }
# print(f"{book['title']} by {book['author']}")

# Exercise 3: Squares of odd numbers
# odd_squares = [i ** 2 for i in range(1, 21) if i % 2 == 1]
# print("Odd squares:", odd_squares)

# Exercise 4: Gradebook
# gradebook = {
#     "Alice": [95, 87, 92],
#     "Bob": [78, 85, 90],
#     "Charlie": [92, 94, 88]
# }
#
# for student, grades in gradebook.items():
#     average = sum(grades) / len(grades)
#     print(f"{student}'s average: {average:.1f}")

print("\n" + "="*50)
print("Congratulations! You've mastered data structures!")
print("Run this file with: python lesson4_data_structures.py")
print("="*50)
