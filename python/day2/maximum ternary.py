a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))
maximum = a if a > b else b
maximum = maximum if maximum > c else c
maximum = maximum if maximum > d else d
print("Maximum:", maximum)
