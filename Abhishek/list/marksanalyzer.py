# Marks Analyzer
marks = [int(x) for x in input("Enter marks separated by space: ").split()]
print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Average:", round(sum(marks) / len(marks), 2))
