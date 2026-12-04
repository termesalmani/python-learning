
name = input ("what's your name? ")

#Remove whitespace from str
name = name.strip()

#Capitalize user's name (just first letter)
name = name.capitalize()

#Capitalize first letter of each word
name = name.title()

#Remove whitespace from str and Capitalize first letter of each word
name = name.strip().title()

#another way
name = input ("what's your name? ").strip().title()
print(f"Hello ,{name}")

#split user's name into first name and last name
first , last = name.split(" ")
print(f"Hello, {first}")


