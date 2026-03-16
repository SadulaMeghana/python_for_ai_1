print("Hello, World!")
print("I'm learning Python for AI")
print("My name is [Your Name]")
print("Today is a great day to code!") 
name = "Meghana" 
is_student = True 
age = 25
print(is_student) 

name = "Python Learner!" 
print(f"Hello {name}") 

numbers=[1,2,3,4,5]
print(f"numbers : {numbers}") 

total=sum(numbers)
print(f"Total : {total}") 

message = "Hello" 
print(message + " World!") 
message = message.upper()
print(message) 

score = 10 
score = score + 5 
print(score) 
age = int("25") + 5 # converted string to number.
print(age) 

print(type(42))
print(type("Hello World"))
print(type(48.0)) 

age = 25 
name = "Meghana" 
print(type(name)) 

total= 10 + 5 
print(total) 
change = 20 - 6 
print(change)  

area = 6 * 4 
print(area) 
half = 10 / 2 
print(half) 

square = 5 ** 2 
cube = 6 ** 3 
print(cube) 

power8= 2 ** 8 
print(power8) 

result = 10 / 3 
print(result) 
result = 10 // 3 
print(result) 

million = 1_000_000 #python style 
print(million)  

"""This is a multiline paragraph""" 
first_name = "John" 
last_name = "Doe" 
print(first_name+" "+last_name) 

stars = "*" * 5
stars1 = ("*"+" ") * 5 
print(stars) 
print(stars1) 

message = "Meghana" 
print(len(message)) 
empty = "" 
print(len(empty)) 

result = "Age: " + str(25) 
print(result) 
 
message = "Software Employee" 
print(f"I'm a {message}") 

age = 18 
can_vote = age>=18 
print(can_vote) 

score = 75 
passed = score > 60 
print(passed) 

age = 25 
print(age == 25) # 25 == 25  True
print(age != 30) # 25!=30 True

print(age > 20)      # True - greater than
print(age < 30)      # True - less than
print(age >= 25)     # True - greater or equal
print(age <= 25)     # True - less or equal 

is_logged_in = True
if is_logged_in:
    print("Welcome") 


print(10 + 3)
print(10 - 3)
print(10 * 3) 
print(10 / 3) 

print(10 // 3)
print(10 % 3) 
print(10 ** 3)

result = 2 + 3 * 4      # 14 (not 20!)
result = (2 + 3) * 4    # 20 (parentheses first)

vote = 18 

print(vote == 18) # True 
print(vote <= 18) # True
print(vote >= 18) # True 
print(vote != 18) #False
print(vote > 18)  # False
print(vote < 18)  #False 

age = 25 
has_license= True 
can_drive= age>=18 and has_license
print(can_drive) #True 

day= "Saturday" 
is_weekend = day=="Saturday" or day=="Sunday" 
print(is_weekend) #True 

age = 25
is_adult= age>= 18 
is_child= not is_adult 
print(is_child) #False 

age = 16
can_vote= age>=18 
is_not_eligible= not can_vote 
print(is_not_eligible) #True 

# Wrong
average = 10 + 20 + 30 / 3  # 40.0

# Right
average = (10 + 20 + 30) / 3  # 20.0 

first_name = "Jane" 
last_name = "Doe" 
age= 27 

print(first_name+" "+last_name) 
print(f"Hello {first_name}")
print(f"I'm {first_name} and I'm {age} years old.") 

text = "Python Programming" 
print(text.upper())
print(text.lower())
print(text.title()) 
print(text.capitalize()) 

company = "   Zomato   " 
print(company.strip()) 
 
price= "$40.50" 
print(price.strip("$")) 

message = "I love Python programming with Python"

# Check if something exists
print("programming" in message)        # True
print(message.startswith("I"))   # True
print(message.endswith("Python")) # True 
print("Meghana" in message)  #False
 
# Find position
print(message.find("Python"))     # 7 (first occurrence)
print(message.count("Python"))    # 2 (number of times)
print(message.count("programming")) # 1
print(message.count("India"))  # 0

# Replace
new_message = message.replace("Python", "JavaScript")
print(new_message)  # "I love JavaScript programming with JavaScript" 

age = 10

if age >= 18:
    print("You can vote!")
    print("You're an adult") 
else: 
    print("Not Eligible")    

score = 85

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement") 


has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first") 


## **Multiple conditions** 
## ***Getting Started- If statements* I'm WEAK

# Combine conditions with
age = 25
has_license = True 
weekend = True 
holiday = False 
raining = False

# Both must be True
if age >= 18 and has_license:
    print("You can drive!") #You can drive!

# At least one must be True
if weekend or holiday:
    print("No work today!") # No work today!

# Reverse the condition
if not raining:
    print("Let's go outside!") #Let's go outside! 

## ***Getting Started- Loops* I'm WEAK
for i in range(5):
    print("Hello!") 

for i in range(5,10): 
    print(i) 


for i in range(1, 6):
    print(i)
# Output: 1, 2, 3, 4, 5

# Count by 2s
for i in range(0, 10, 2):
    print(i)
# Output: 0, 2, 4, 6, 8 

name = "Meghana" 
for letter in name: 
    print(letter) 

colors = ["red", "blue", "green"]
for color in colors:
    print(f"I like {color}")

# Output:
# I like red
# I like blue
# I like green 

count = 0
while count < 5:
    print(f"Count is {count}")
    count = count + 1  # Increase count by 1

# Output:
# Count is 0
# Count is 1
# Count is 2
# Count is 3
# Count is 4 

name = "Meghana"
index = 0

# Loop as long as the index is less than the total length of the name
while index < len(name):
    print(name[index])
    index += 1  # Increment the counter to move to the next letter 

