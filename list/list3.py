numbers = []
for x in range(5):
    n = int(input("Enter a Number: "))
    numbers.append(n)
print(numbers)

total = 0
for n in numbers:
    total = total + n
print(total)
