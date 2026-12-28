n = int(input("Enter n: "))
even_sum = 0
odd_sum = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        even_sum = even_sum + i
    else:
        odd_sum = odd_sum + i
print("Sum of Even =", even_sum)
print("Sum of Odd =", odd_sum)
