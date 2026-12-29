# 1.Given a list of integers, print the sum of numbers between two integers a and b. Assume a < b
# 	Input
# 	Array = [4, 1, 4, 8, 2, 4, 10, 1]
# 	a = 3
# 	b = 7
arr = [4, 1, 4, 8, 2, 4, 10, 1]
a = 3
b = 7

total = 0
for num in arr:
    if a < num < b:
        total += num

print(total)
