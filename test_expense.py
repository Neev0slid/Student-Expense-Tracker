import unittest
from main import calculate_total

class ExpenseTests(unittest.TestCase):
    def test_total_of_two_expenses(self):
        expenses = [
            {"amount": "50.00"},
            {"amount": "30.00"}
        ]
        self.assertEqual(calculate_total(expenses), 80.0)

    def test_total_of_empty_list(self):
        self.assertEqual(calculate_total([]), 0)

    def test_total_with_decimal_amounts(self):
        expenses = [
            {"amount": "12.50"},
            {"amount": "7.25"}
        ]
        self.assertEqual(calculate_total(expenses), 19.75)

if __name__ == "__main__":
    unittest.main()
