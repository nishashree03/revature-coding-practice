a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))
if a > b and a > c and a > d:
    maximum = a
elif b > c and b > d:
    maximum = b
elif c > d:
    maximum = c
else:
    maximum = d
print("Maximum:", maximum)
