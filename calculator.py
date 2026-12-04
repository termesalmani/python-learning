x = 1
y = 2
z = x + y
print(z)

#going further with numbers
x = input("what's x?")
y = input("what's y?")
z = int(x) + int(y)
print(z)

#going more further with numbers(Aadade Sahih)
x = int(input("what's x?"))
y = int(input("what's y?"))
print(x + y)

#working with float(Aadade Aashari)
x = float(input("what's x?"))
y = float(input("what's y?"))
print(x + y)

#rounding floats
x = float(input("what's x?"))
y = float(input("what's y?"))
z = round(x + y)
print(z)

#another way for rounding floats
x = float(input("what's x?"))
y = float(input("what's y?"))
z = round(x + y)
print(f"{z}")

#seperate three ziros in big numbers
x = float(input("what's x?"))
y = float(input("what's y?"))
z = round(x + y)
print(f"{z:,}")

#using divide
x = float(input("what's x?"))
y = float(input("what's y?"))
z = x / y
print(z)

#rounding float in 2(Aashar)
x = float(input("what's x?"))
y = float(input("what's y?"))
z = (x / y)
print(round(z,2))

#another way wirhout round comand but f
x = float(input("what's x?"))
y = float(input("what's y?"))
z = (x / y)
print(f"{z:.2f}")