n = int(input("Enter how many numbers: "))
total = 0
for i in range(n):
    num = int(input("Enter a number: "))
    fact = 1
    for j in range(1, num + 1):
        fact = fact * j
    total = total + fact
print("Sum of factorials:", total)
