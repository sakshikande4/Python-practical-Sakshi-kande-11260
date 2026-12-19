
# Unit: 2
# Question: 2.2

# Global variable
total_operations = 0


# Fibonacci using recursion
def fibonacci(n):

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Factorial using recursion
def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive list sum
def list_sum(numbers):

    if len(numbers) == 0:
        return 0

    return numbers[0] + list_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, target, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)

    else:
        return binary_search(arr, target, mid + 1, high)


# Default and keyword arguments
def calculate(a, b=10):

    return a + b


# Global and local scope
def count_operation():

    global total_operations

    local_count = 1

    total_operations += local_count

    print("Local Count:", local_count)
    print("Global Count:", total_operations)


# Data transformation pipeline
def data_pipeline(numbers):

    # Remove negative numbers
    clean = list(filter(lambda x: x >= 0, numbers))

    # Extract even numbers
    even = list(filter(lambda x: x % 2 == 0, clean))

    # Calculate discounted values
    discounted = list(map(lambda x: x * 0.90, even))

    # Calculate squared values
    squared = list(map(lambda x: x ** 2, even))

    print("Original List:", numbers)
    print("Clean List:", clean)
    print("Even Numbers:", even)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


# Main Menu
while True:

    print("\n===== RECURSIVE TOOLKIT =====")

    print("1. Fibonacci, Factorial and List Sum")
    print("2. Binary Search")
    print("3. Default and Keyword Arguments")
    print("4. Local and Global Scope")
    print("5. Data Transformation Pipeline")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        n = int(input("Enter a number: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        print("Fibonacci Sequence:")

        for i in range(n):
            print(fibonacci(i), end=" ")

        print("\nFactorial:", factorial(n))

        numbers = list(map(int, input(
            "Enter numbers separated by spaces: "
        ).split()))

        print("List Sum:", list_sum(numbers))

    elif choice == "2":

        arr = list(map(int, input(
            "Enter sorted numbers: "
        ).split()))

        target = int(input("Enter number to search: "))

        result = binary_search(arr, target, 0, len(arr) - 1)

        if result != -1:
            print("Element found at index:", result)
        else:
            print("Element not found.")

    elif choice == "3":

        a = int(input("Enter first number: "))

        # Default argument
        print("Default Argument Result:", calculate(a))

        b = int(input("Enter second number: "))

        # Keyword arguments
        print("Keyword Argument Result:", calculate(a=a, b=b))

    elif choice == "4":

        count_operation()

    elif choice == "5":

        numbers = list(map(int, input(
            "Enter numbers separated by spaces: "
        ).split()))

        data_pipeline(numbers)

    elif choice == "6":

        print("Program ended.")
        break

    else:

        print("Invalid choice.")