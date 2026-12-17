'''Create a menu-driven utility featuring: (a) recursive functions for Fibonacci sequence, factorial, and 
recursive list sum/binary search, (b) functions demonstrating default arguments, keyword arguments, and 
local vs. global scope tracking total operations executed, and (c) a data-transformation pipeline using 
lambda , filter() , and map() to clean negative numbers, extract evens, and compute discounted/squared 
values on a user-supplied list'''


# MENU-DRIVEN RECURSION AND DATA TRANSFORMATION UTILITY

# Global variable to track total operations
total_operations = 0


# Function to update global operation count
def track_operation():
    global total_operations
    total_operations += 1


# ==========================================
# 1. RECURSIVE FUNCTIONS
# ==========================================

# Fibonacci Series
def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Factorial
def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum
def list_sum(numbers):

    if len(numbers) == 0:
        return 0

    return numbers[0] + list_sum(numbers[1:])


# Recursive Binary Search
def binary_search(numbers, target, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if numbers[mid] == target:
        return mid

    elif target < numbers[mid]:
        return binary_search(numbers, target, low, mid - 1)

    else:
        return binary_search(numbers, target, mid + 1, high)


# ==========================================
# 2. FUNCTIONS AND ARGUMENTS
# ==========================================

# Default Arguments
def greet(name="Student"):
    print("Welcome", name)


# Keyword Arguments
def student_details(name, course, year):
    print("Name:", name)
    print("Course:", course)
    print("Year:", year)


# Local and Global Scope
def operation_demo():

    local_operations = 0

    local_operations += 1

    track_operation()

    print("Local Operations:", local_operations)
    print("Global Operations:", total_operations)


# ==========================================
# 3. DATA TRANSFORMATION PIPELINE
# ==========================================

def data_pipeline():

    try:
        numbers = list(map(
            int,
            input("Enter numbers separated by spaces: ").split()
        ))

    except ValueError:
        print("Please enter valid integers!")
        return

    # Step 1: Remove negative numbers
    clean_numbers = list(filter(
        lambda x: x >= 0, numbers
    ))

    # Step 2: Extract even numbers
    even_numbers = list(filter(
        lambda x: x % 2 == 0, clean_numbers
    ))

    # Step 3: Calculate discounted values (10% discount)
    discounted = list(map(
        lambda x: x * 0.90, even_numbers
    ))

    # Step 4: Calculate squared values
    squared = list(map(
        lambda x: x ** 2, even_numbers
    ))

    print("\n===== DATA TRANSFORMATION REPORT =====")

    print("Original List:", numbers)
    print("Cleaned List:", clean_numbers)
    print("Even Numbers:", even_numbers)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)

    track_operation()


# ==========================================
# 4. MAIN MENU
# ==========================================

while True:

    print("\n========== MENU UTILITY ==========")

    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Local and Global Scope")
    print("8. Data Transformation Pipeline")
    print("9. Show Total Operations")
    print("10. Exit")

    choice = input("\nEnter your choice: ")

    # Fibonacci
    if choice == "1":

        try:
            n = int(input("Enter number of terms: "))

            if n <= 0:
                print("Enter a positive number!")
                continue

            print("Fibonacci Sequence:")

            for i in range(n):
                print(fibonacci(i), end=" ")

            print()
            track_operation()

        except ValueError:
            print("Invalid input!")

    # Factorial
    elif choice == "2":

        try:
            n = int(input("Enter a number: "))

            if n < 0:
                print("Factorial is not defined for negative numbers!")
                continue

            print("Factorial:", factorial(n))
            track_operation()

        except ValueError:
            print("Invalid input!")

    # Recursive List Sum
    elif choice == "3":

        try:
            numbers = list(map(
                int,
                input("Enter numbers separated by spaces: ").split()
            ))

            print("List:", numbers)
            print("Sum:", list_sum(numbers))

            track_operation()

        except ValueError:
            print("Invalid input!")

    # Recursive Binary Search
    elif choice == "4":

        try:
            numbers = list(map(
                int,
                input("Enter sorted numbers separated by spaces: ").split()
            ))

            numbers.sort()

            target = int(input("Enter number to search: "))

            result = binary_search(
                numbers, target, 0, len(numbers) - 1
            )

            if result != -1:
                print("Element found at index:", result)
            else:
                print("Element not found!")

            track_operation()

        except ValueError:
            print("Invalid input!")

    # Default Arguments
    elif choice == "5":

        name = input("Enter your name (press Enter for default): ")

        if name == "":
            greet()
        else:
            greet(name)

        track_operation()

    # Keyword Arguments
    elif choice == "6":

        student_details(
            year=2,
            name="Tanisha",
            course="B.Tech CSE AI/ML"
        )

        track_operation()

    # Local and Global Scope
    elif choice == "7":

        operation_demo()

    # Data Transformation Pipeline
    elif choice == "8":

        data_pipeline()

    # Display Total Operations
    elif choice == "9":

        print("Total Operations Executed:", total_operations)

    # Exit
    elif choice == "10":

        print("Thank you for using the utility!")
        print("Total Operations:", total_operations)
        break

    else:

        print("Invalid choice! Please try again.")
        continue
