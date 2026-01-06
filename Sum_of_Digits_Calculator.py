num = input("Enter a whole number (positive or negative): ")

if num.lstrip('-').isdigit():
    total = 0
    for digit in num:
        if digit.isdigit():
            total += int(digit)
    print(f"The sum of the digits in {num} is: {total}")
else:
    print("Invalid input! Please enter a valid whole number.")

