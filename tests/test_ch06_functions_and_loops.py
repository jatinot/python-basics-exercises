import unittest

# Assuming a function named 'greet' exists in ch06-functions-and-loops/exercise1.py
# and a function named 'is_even' exists in ch06-functions-and-loops/exercise2.py
# Adjust imports based on actual file names and function names

class TestFunctionsAndLoops(unittest.TestCase):

    def test_greet(self):
        # Placeholder test - replace with actual test for greet function
        try:
            from ch06-functions-and-loops.exercise1 import greet
            self.assertEqual(greet("World"), "Hello, World!")
        except ImportError:
            self.skipTest("greet function not found")

    def test_is_even(self):
        # Placeholder test - replace with actual test for is_even function
        try:
            from ch06-functions-and-loops.exercise2 import is_even
            self.assertTrue(is_even(2))
            self.assertFalse(is_even(3))
        except ImportError:
            self.skipTest("is_even function not found")

if __name__ == '__main__':
    unittest.main()