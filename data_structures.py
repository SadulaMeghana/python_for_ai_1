fruits = ["guava", "orange", "grapes"]
print(fruits[2]) 
print(fruits[3]) # IndexError: list index out of range 

mixed_list=["Meghana", "rose", 4.0, 5] 
print(mixed_list[0])
print(mixed_list[2]) 
print(mixed_list[-1]) 
print(mixed_list[-4]) # Meghana 
print(mixed_list[0:3]) # ['Meghana', 'rose', 4.0] 

mixed_list[0]="Lily"
print(mixed_list) # ['Lily', 'rose', 4.0, 5] 

mixed_list.append("Sunflower") 
print(mixed_list) # ['Lily', 'rose', 4.0, 5, 'Sunflower'] 
mixed_list.insert(1,"tulasi") 
print(mixed_list)  # ['Lily', 'tulasi', 'rose', 4.0, 5, 'Sunflower'] 

mixed_list.remove("rose") 
# mixed_list.remove("Tiger") # list.remove("Tiger"): Tiger not in list
print(mixed_list)   # ['Lily', 'tulasi', 4.0, 5, 'Sunflower'] 
last=mixed_list.pop() 
print(last)
print(mixed_list) # ['Lily', 'tulasi', 4.0, 5] 

del mixed_list[0]
print(mixed_list) # ['tulasi', 4.0, 5] 
del mixed_list[-2] 
print(mixed_list) # ['tulasi', 5] 

# List Methods 

numbers = [3, 1, 4, 1, 5, 9]

# Information
print(len(numbers))         # 6 (length)
print(numbers.count(1))     # 2 (count occurrences)
print(numbers.index(4))     # 2 (find position)

# Sorting
numbers.sort()              # Sort in place
print(numbers)              # [1, 1, 3, 4, 5, 9]

numbers.reverse()           # Reverse order
print(numbers)              # [9, 5, 4, 3, 1, 1]

# Copy
new_list = numbers.copy()   # Create a copy 


fruits = ["kiwi", "banana", "orange", "guava", "grapes"]

# Check if item exists
if "apple" in fruits:
    print("Found apple!")

# Check if list is empty
if fruits:
    print("List has items")
else:
    print("List is empty")  

##**  fruits=["apple", "banana", "orange"] **##     
# Found apple!  
# List has items 

##**  fruits=["kiwi", "banana", "orange"] **##      
# List has items 

##**  fruits=[] **##
# List is empty 

numbers = [1, 2, 3, 4]
for num in numbers:
    if num == 2:
        numbers.remove(num) 
print(numbers) 

#DICTIONARIES 

# Empty dictionary
my_dict = {}

# Dictionary with data
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
} 
print(person) # {'name': 'Alice', 'age': 30, 'city': 'New York'} 

# Different ways to create
scores = dict(math=95, english=87, science=92) 
print(scores) # {'math': 95, 'english': 87, 'science': 92} 

person = {"name": "Alice", "age": 30, "city": "New York"}

# Get values by key
print(person["name"])       # "Alice"
print(person["age"])        # 30

# Safer with get()
print(person.get("job"))    # None (no error)
print(person.get("job", "Unknown"))  # "Unknown" (default) 

person = {"name": "Alice", "age": 30}

# Add or update
person["email"] = "alice@email.com"  # Add new
person["age"] = 31                   # Update existing
print(person) 

# Remove items
del person["email"]               # Remove by key
age = person.pop("age")           # Remove and return
person.clear()                    # Remove all items
print(person) 
 
person = {"name": "John", "age": 30, "city": "New York"}

# Get all keys, values, or items
print(person.keys())    # dict_keys(['name', 'age', 'city'])
print(person.values())  # dict_values(['Alice', 30, 'New York'])
print(person.items())   # dict_items([('name', 'Alice'), ...])

# Check if key exists
if "name" in person:
    print("Name found!")

# Update multiple values
person.update({"age": 31, "job": "Engineer"})
print(person) # {'name': 'John', 'age': 31, 'city': 'New York', 'job': 'Engineer'} 

# [Nested Dictionaries]
# Dictionary of dictionaries 
students = {
    "alice": {"age": 20, "grade": "A"},
    "bob": {"age": 21, "grade": "B"},
    "charlie": {"age": 19, "grade": "A"}
}

# Access nested data
print(students["alice"]) # {'age': 20, 'grade': 'A'} 
print(students["alice"]["grade"])  # "A" 

good_dict_1 = {(1, 2): "value"}  # Tuple is OK
good_dict_2 = {"1,2": "value"}   # String is OK
print(good_dict_1) # {(1, 2): 'value'} 
print(good_dict_2) # {'1,2': 'value'}

# Empty tuple
empty = ()

# Tuple with items
point = (3, 5)
print(point)
colors = ("red", "green", "blue")
print(colors) 

# Single item tuple needs comma!
single = (42,)  # Note the comma 
print(single)
not_tuple = (42)  # This is just 42 in parentheses 
print(not_tuple) # 42 

# Without parentheses (implicit)
coordinates = 10, 20 
print(coordinates) # (10, 20) 

point = (3, 5)
colors = ("red", "green", "blue")

# Get items
print(point[0])      # 3
print(colors[-1])    # "blue" 
print(colors[-5])    # IndexError: tuple index out of range 

# Slicing works too
print(colors[0:5])  # ('red', 'green', 'blue')
print(colors[0:2])  # ("red", "green") 

# Unpack values
point = (3, 5)
x, y = point  # x = 3, y = 5 
print(point)  # (3, 5) 
print(x,y)    # 3 5

# Multiple assignment
a, b, c = 1, 2, 3  # Same as (1, 2, 3)
print(a,b,c)       # 1 2 3 
print(a)           # 1
# Swap variables elegantly
x, y = y, x  # Swaps values 
print(x,y)   # 5 3




def greet():
    print("Hello, world!")
    print("Welcome to Python!")

# Call the function
greet() 

def greet(name):
    print(f"Hello {name}!") 
    print("Welcome to Python!") 

name="Meghana"
greet(name)   

def say_goodbye():
    print("Goodbye!")
    print("See you later!")

# Call it multiple times
say_goodbye()
say_goodbye()
say_goodbye() 

def say_goodnight():
    print("Good Night") 
    print("Sweet dreams") 


for i in range(5):
    say_goodnight() 
 # or 
times=5 
for i in range(times): # control the number of times dynamically
    say_goodnight()    

def check_weather():
    temperature = 20
    if temperature > 30:
        print("It's hot!")
    else:
        print("Nice weather!")

# Use the function
check_weather()     


def calculate_price():
    price = 100
    tax = price * 0.1
    print(f"Total: {price + tax}")

calculate_price()  # Total: 110 


discount_rate = 0.15  # Global variable

def apply_discount(price):
    discount = price * discount_rate  # Can read global variable
    return price - discount

result = apply_discount(100)
print(result)  # 85.0 

counter = 0  # Global variable

def increment():
    global counter  # Declare we want to modify the global variable
    counter += 1

increment()
increment()
print(counter)  # 2 


def multiply(number):
    print(number*2)

multiply(5)
multiply(10) 

def introduce(name, age):
    print(f"My name is {name}")
    print(f"I am {age} years old")

# Call with values
introduce("Alice", 25)
introduce("Bob", 30) 

def calculate_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

# Order matters!
calculate_total(100, 0.08, 10)  # $98.0  

def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

# Use default
greet("Alice")           # Hello, Alice!

# Override default
greet("Bob", "Hi")       # Hi, Bob!
greet("Charlie", "Hey")  # Hey, Charlie! 

def create_profile(name, age, city):
    print(f"{name}, {age}, from {city}")

# Positional arguments (order matters)
create_profile("Alice", 25, "NYC")

# Keyword arguments (order doesn't matter)
create_profile(age=25, city="US", name="Alan")
create_profile(name="Bob", city="LA", age=30) 

def add_return(a, b):
    return a + b 

result = add_return(5,3) 
print(result) 

def calculate_area(width, height):
    area = width * height
    return area

# Store the returned value
room_area = calculate_area(10, 12)
print(f"Room size: {room_area} sq ft")  # Room size: 120 sq ft 


def get_min_max(numbers):
    return min(numbers), max(numbers)

# Get both values
minimum, maximum = get_min_max([5, 2, 8, 1, 9])
print(f"Min: {minimum}, Max: {maximum}")  # Min: 1, Max: 9

# Or as a tuple
result = get_min_max([5, 2, 8, 1, 9])
print(result)  # (1, 9) 


def multiply(a, b):
    return (a * b)

result = multiply(3, 4)  
total = result + 10      
print(result) 
print(total)



import math
# Now use: math.sqrt(16)  
print(math.sqrt(16))   # 4.0 

import random

# Use module functions
number = random.randint(1, 10)
choice = random.choice(["apple", "banana", "orange"])  
print(number) 
print(choice)  

# Date and time
import datetime
today = datetime.date.today()
print(today)  # today's date.

# Operating system
import os
current_dir = os.getcwd()
print(current_dir) #d:\MEGHANA\FLM Course\PythonProjects_1 17Feb2026\python_for_ai_1

# JSON data
import json
data = {"name": "Alice", "age": 30}
json_string = json.dumps(data) 
print(data) # {'name': 'Alice', 'age': 30} 
print(json_string) #{"name": "Alice", "age": 30} 

from math import sqrt, pi
result = sqrt(16) 
radius = 2
circle_area = pi * radius ** 2 
print(result) #4.0
print(circle_area) # 12.566370614359172 

# Import with alias
import pandas as pd 
data = {"name": "Alice", "age": 30}
df = pd.DataFrame(data, index=[0])
print(df) 
# Or make the values lists:
import pandas as pd 

data = {"name": ["Alice"], "age": [30]}
df = pd.DataFrame(data)
print(df) 

# Web requests
import requests

response = requests.get("https://api.example.com/data")
data = response.json()
print(data)

# Data analysis
import pandas as pd

# Create a simple DataFrame
data = {
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['NYC', 'LA', 'Chicago']
}
df = pd.DataFrame(data)
print(df) #       name  age     city
          #        0    Alice   25      NYC
          #        1      Bob   30       LA
          #        2  Charlie   35  Chicago 


          