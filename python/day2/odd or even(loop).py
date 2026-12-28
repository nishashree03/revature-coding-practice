n = int(input("Enter n: "))
print("Odd:", end=" ")
for i in range(1, n + 1):
    if i % 2 != 0:
        print(i, end=" ")
print("\nEven:", end=" ")
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i, end=" ")
