# Solution to Exercise 5: Conditional Statements

# This program uses conditional statements to check a number.

# Get a number from the user.
number = int(input("Enter a number: "))

# Check if the number is positive, negative, or zero.
if number > 0:
    print("The number is positive.")
elif number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")