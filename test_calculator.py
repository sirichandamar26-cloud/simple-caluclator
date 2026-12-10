import unittest
from calculator import divide

class TestCalculator(unittest.TestCase):

    def test_normal_division(self):
        self.assertEqual(divide(10, 2), 5)

    def test_division_by_zero(self):
        self.assertEqual(
            divide(10, 0),
            "Error: Cannot divide by zero"
        )

if __name__ == "__main__":
    unittest.main()