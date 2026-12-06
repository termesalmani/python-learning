#Name Cleaner
#name = input("what's your name?").strip()
#print("Hello,",name)

#Name Formatting
#name = input("what's your name?").capitalize()
#print(name)

#name = input("what's your name?").title()
#print(name)

#Smart Name Cleaner
#name = input("what's your name?").title().strip()
#print("Welcome, ",name,"!",sep="")

#First and Last Name
#name = input("what's your name?").title()
#first,last = name.split()
#print("First name:",(first))
#print("Last name:",(last))

#Age Calculator
#age = int(input("How old are you?"))
#future_age = age + 5
#print("Your age:",age)
#print("In five years:",future_age)

#Shopping Calculator
#first_price = float(input("What's the First price?"))
#second_price = float(input("What's the Second price?"))
#total = first_price + second_price
#print("First price:",first_price)
#print("Second price:",second_price)
#print("Total:",total,"euros")

#Rounding Numbers
#first_number = float(input("What's the First number?"))
#second_number = float(input("What's the Second number?"))
#total = first_number + second_number
#print("First number:",first_number)
#print("Second number:",second_number)
#print("Rounded:",round(total))
#print("Precise:",round(total,2))

#Large Number Formatter
#first_number = int(input("What's the First number?"))
#second_number = int(input("What's the Second number?"))
#total = first_number + second_number
#print(f"First number:{first_number}")
#print(f"Second number:{second_number}")
#print(f"Total:{total:,}")

#Restaurant Bill Splitter
#bill = float(input("what's the total bill?"))
#people = int(input("what's the number of people?"))
#pay = bill/people
#print("Total bill:",bill)
#print("Number of people:",people)
#print(f"Each person pays: {pay:.2f} euros")

#My First Function
#def welcome():
   # print("Welcome to Python!")
   # print("Let's start learning!")

#welcome()
#welcome()

#Personalized Greeting
name = input("what's your name?")

def greet(to=Guest):
    print("Hello, Guest!")
    print("Your name:",to=name)
    print(f"Hallo,{name}!")

greet()
greet(to)
