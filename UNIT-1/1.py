'''Build a multi-option console program using while, for, and if-elif-else that accepts numeric input 
(with explicit type casting and validation) to perform: (a) Prime factors & prime check, (b) Armstrong 
& Palindrome verification, (c) GCD/LCM calculation using operators, and (d) A nested-loop numeric pyramid 
pattern. Use continue to re-prompt invalid choices, pass as a placeholder for a future option, and break to 
exit.'''


while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Validate menu choice
    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        # Prime Factors and Prime Check
        num = input("Enter a positive integer: ")

        if not num.isdigit() or int(num) == 0:
            print("Invalid number!")
            continue

        num = int(num)

        # Prime Check
        count = 0
        for i in range(1, num + 1):
            if num % i == 0:
                count += 1

        if count == 2:
            print(num, "is a Prime Number.")
        else:
            print(num, "is not a Prime Number.")

        # Prime Factors
        print("Prime Factors:")
        n = num
        factor = 2

        while n > 1:
            if n % factor == 0:
                print(factor, end=" ")
                n = n // factor
            else:
                factor += 1

        print()

    elif choice == 2:
        # Armstrong and Palindrome Check
        num = input("Enter a positive integer: ")

        if not num.isdigit() or int(num) == 0:
            print("Invalid number!")
            continue

        num = int(num)
        original = num

        # Armstrong Check
        temp = num
        digits = len(str(num))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp = temp // 10

        if total == original:
            print(original, "is an Armstrong Number.")
        else:
            print(original, "is not an Armstrong Number.")

        # Palindrome Check
        temp = num
        reverse = 0

        while temp > 0:
            digit = temp % 10
            reverse = reverse * 10 + digit
            temp = temp // 10

        if reverse == original:
            print(original, "is a Palindrome.")
        else:
            print(original, "is not a Palindrome.")

    elif choice == 3:
        # GCD and LCM Calculation
        a = input("Enter first positive integer: ")
        b = input("Enter second positive integer: ")

        if not a.isdigit() or not b.isdigit():
            print("Invalid input!")
            continue

        a = int(a)
        b = int(b)

        if a == 0 or b == 0:
            print("Please enter non-zero integers.")
            continue

        x = a
        y = b

        # GCD using Euclidean Algorithm
        while y != 0:
            remainder = x % y
            x = y
            y = remainder

        gcd = x
        lcm = (a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        # Numeric Pyramid Pattern
        rows = input("Enter number of rows (1-9): ")

        if not rows.isdigit() or int(rows) < 1 or int(rows) > 9:
            print("Invalid rows! Enter between 1 and 9.")
            continue

        rows = int(rows)

        for i in range(1, rows + 1):
            for j in range(1, rows - i + 1):
                print(" ", end="")

            for k in range(1, i + 1):
                print(k, end=" ")

            print()

    elif choice == 5:
        # Placeholder for future option
        pass

    elif choice == 6:
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")
        continue
