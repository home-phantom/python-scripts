totalOdd = 0
totalEven = 0


for i in range (1, 21):
    if i % 2 == 0:
        print(i, "is even")
        totalEven += 1
    else:
        print(i, "is odd")
        totalOdd += 1

print("Total even numbers:", totalEven)
print("Total odd numbers:", totalOdd)