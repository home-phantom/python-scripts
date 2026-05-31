TotalOddAsked = 0
TotalEvenAsked = 0

while True:
    number = int(input("Enter a number to analyze: "))

    if number == 67:
        print("Infinite 67 mode activated...")
        while True:
            print("67 alpha boss")

    elif number % 2 == 0:
        print(number, "is even")
        TotalEvenAsked += 1

    else:
        print(number, "is odd")
        TotalOddAsked += 1

    answer = input("Do you want to analyze another number? (yes/no): ").lower()

    if answer != "yes":
        break

print("Total even numbers analyzed:", TotalEvenAsked)
print("Total odd numbers analyzed:", TotalOddAsked)