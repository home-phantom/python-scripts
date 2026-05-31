print("WELCOME TO PHANTOM'S NUMBER SCANNER")

while True:
    print("\nPlease select a number scanner:")
    print("1--> Check Number")
    print("2--> Check Range")
    print("3--> EXIT")

    choice = int(input("Enter your choice (1, 2, or 3): "))

    if choice == 1:
        number = int(input("Enter a number to analyze: "))
        if number % 2 == 0:
            print(number, "is even")
        else:
            print(number, "is odd")

    elif choice == 2:
        start = int(input("Enter the starting number: "))
        end = int(input("Enter the ending number: "))

        for i in range(start, end + 1):
            if i % 2 == 0:
                print(i, "is even")
            else:
                print(i, "is odd")

    elif choice == 3:
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")