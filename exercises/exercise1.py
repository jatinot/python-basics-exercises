"""
Exercise 1: Addition Function

This module defines a simple addition function.
"""

import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def add(x, y):
    """
    Adds two numbers together.

    Args:
        x: The first number.
        y: The second number.

    Returns:
        The sum of x and y.

    Raises:
        TypeError: If either x or y is not a number (int or float).
    """
    logging.info(f"Adding {x} and {y}")  # Log the input values

    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        logging.error(f"Invalid input: x={x}, y={y}. Both inputs must be numbers.")
        raise TypeError("Both inputs must be numbers (int or float).")

    try:
        result = x + y
        logging.info(f"Result: {result}")  # Log the result
        return result
    except Exception as e:
        logging.exception(f"An error occurred during addition: {e}")  # Log the exception
        raise  # Re-raise the exception to propagate it

if __name__ == '__main__':
    # Example usage
    try:
        num1 = 5
        num2 = 3
        sum_result = add(num1, num2)
        print(f"The sum of {num1} and {num2} is: {sum_result}")

        num3 = 2.5
        num4 = 7.5
        sum_result2 = add(num3, num4)
        print(f"The sum of {num3} and {num4} is: {sum_result2}")

        # Example of error handling
        num5 = "hello"
        num6 = 5
        sum_result3 = add(num5, num6)
        print(f"The sum of {num5} and {num6} is: {sum_result3}") # This line will not be reached

    except TypeError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")