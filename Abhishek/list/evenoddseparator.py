# Even-Odd Separator
numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]
even = []
odd = []
for n in numbers:
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)
print("Even numbers:", even)
print("Odd numbers:", odd)
