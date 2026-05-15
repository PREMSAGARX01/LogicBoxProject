# Pattern Generator and Number Analyzer

print("Welcome to the Pattern Generator and Number Analyzer!")

while True:
    print("\nSelect an option:")
    print("1. Generate a Pattern")
    print("2. Analyze a Range of Numbers")
    print("3. Exit")

    choice = input("Enter your choice: ")

    # Pattern Generator
    if choice == "1":

        rows = int(input("Enter the number of rows for the pattern: "))

        # Validation using break
        if rows <= 0:
            print("Invalid row count! Rows must be greater than 0.")
            break

        print("\nPattern:")

        # Right-angled triangle using nested loops
        for i in range(1, rows + 1):
            for j in range(i):
                print("*", end="")
            print()

    # Number Analyzer
    elif choice == "2":

        start = int(input("Enter the start of the range: "))
        end = int(input("Enter the end of the range: "))

        # Input validation
        if end < start:
            print("Error! End number must be greater than or equal to start number.")
            continue

        total = 0

        print("\nNumber Analysis:")

        # Loop through range
        for num in range(start, end + 1):

            # Example of pass statement
            if num == 0:
                pass

            # Odd or Even check
            if num % 2 == 0:
                print("Number", num, "is Even")
            else:
                print("Number", num, "is Odd")

            total += num

        print("Sum of all numbers from", start, "to", end, "is:", total)

    # Exit option
    elif choice == "3":
        print("Exiting the program. Goodbye!")
        break

    # Invalid menu choice
    else:
        print("Invalid choice! Please select a valid option.")