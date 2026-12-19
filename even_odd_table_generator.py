try:
    num = int(input("Enter number: "))
    limit = int(input("Enter the limit of table:"))

    if num <= 0 or limit <= 0:
        raise ValueError("Number and limit must be greater than 0")

    if num % 2 == 0:
        print(f"{num} is an Even number")
    else:
        print(f"{num} is an Odd number")

    for i in range(1, limit + 1):
        print(f"{num} x {i} = {num * i}")

except ValueError:
    print("Invalid input, please enter a whole number greater than 0")