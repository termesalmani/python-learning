# Day 1 - Python Practice
# Exercise 1: Introduction
name = input("What's your name?")
place = input("Where do you live?")
print(f"Hello {name}! You live in {place}")

# Exercise 2: Student Card
name = input("Your name?")
university = input("University?")
print("Student" , name , university , sep=" | ")

# Exercise 3: Welcome Message
name = input("Name?")
print("Welcome, " , end="")
print(name,"!",sep="")

# Exercise 4: Three Ways to Say Hello
name = input("Name?")
print("Hello," , name )
print("Hello, "  +  name)
print(f"Hello, {name}")

# Exercise 5: Personal Profile
# Ask user name
name = input("Name?")
# Ask user city
city = input("where do you live?")
# Ask user dream job
job = input("dream job?")
print("Hello, ", end="" )
print(name ,"!", sep="")
print(city , job , sep=" - ")
print(f"Good luck, {name}!")
