
# Question: 1.1

while True:

    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if choice == 1:

        n = int(input("Enter a positive number: "))

        if n <= 0:
            print("Enter a positive number.")
            continue

        factors = []

        for i in range(1, n + 1):
            if n % i == 0:
                factors.append(i)

        print("Prime Factors:")

        for i in range(2, n + 1):
            if n % i == 0:
                is_prime = True

                for j in range(2, i):
                    if i % j == 0:
                        is_prime = False
                        break

                if is_prime:
                    print(i, end=" ")

        print("\nAll Factors:", factors)

        if len(factors) == 2:
            print("It is a Prime Number.")
        else:
            print("It is not a Prime Number.")

    elif choice == 2:

        n = int(input("Enter a number: "))

        # Armstrong Check
        temp = n
        digits = str(n)
        power = len(digits)
        total = 0

        for digit in digits:
            total += int(digit) ** power

        if total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        # Palindrome Check
        if digits == digits[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == 3:

        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = abs(a), abs(b)

        while y != 0:
            x, y = y, x % y

        gcd = x

        if gcd == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:

        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number of rows.")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")

            print()

    elif choice == 5:

        print("Future option coming soon.")
        pass

    elif choice == 6:

        print("Program ended.")
        break

    else:

        print("Invalid choice.")
        continue