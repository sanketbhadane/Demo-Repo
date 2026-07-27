import unittest

from Calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):

    # -----------------------------
    # Addition Test Cases
    # -----------------------------

    def test_add_positive_numbers(self):
        self.assertEqual(add(10, 5), 15)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-10, -5), -15)

    def test_add_positive_and_negative(self):
        self.assertEqual(add(10, -5), 5)

    def test_add_zero(self):
        self.assertEqual(add(10, 0), 10)

    def test_add_floating_numbers(self):
        self.assertAlmostEqual(add(10.5, 5.5), 16.0)

    def test_add_large_numbers(self):
        self.assertEqual(add(999999999, 1), 1000000000)

    # -----------------------------
    # Subtraction Test Cases
    # -----------------------------

    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-10, -5), -5)

    def test_subtract_zero(self):
        self.assertEqual(subtract(10, 0), 10)

    def test_subtract_result_negative(self):
        self.assertEqual(subtract(5, 10), -5)

    def test_subtract_floating_numbers(self):
        self.assertAlmostEqual(subtract(10.5, 5.2), 5.3)

    # -----------------------------
    # Multiplication Test Cases
    # -----------------------------

    def test_multiply_positive_numbers(self):
        self.assertEqual(multiply(10, 5), 50)

    def test_multiply_negative_numbers(self):
        self.assertEqual(multiply(-10, 5), -50)

    def test_multiply_two_negative_numbers(self):
        self.assertEqual(multiply(-10, -5), 50)

    def test_multiply_zero(self):
        self.assertEqual(multiply(100, 0), 0)

    def test_multiply_floating_numbers(self):
        self.assertAlmostEqual(multiply(2.5, 4), 10.0)

    def test_multiply_large_numbers(self):
        self.assertEqual(multiply(100000, 100000), 10000000000)

    # -----------------------------
    # Division Test Cases
    # -----------------------------

    def test_divide_positive_numbers(self):
        self.assertEqual(divide(10, 5), 2)

    def test_divide_negative_numbers(self):
        self.assertEqual(divide(-10, 5), -2)

    def test_divide_two_negative_numbers(self):
        self.assertEqual(divide(-10, -5), 2)

    def test_divide_zero_by_number(self):
        self.assertEqual(divide(0, 5), 0)

    def test_divide_decimal_result(self):
        self.assertAlmostEqual(divide(10, 3), 3.33333, places=5)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    # -----------------------------
    # Functional Test Cases
    # -----------------------------

    def test_multiple_operations(self):
        result = divide(multiply(add(5, 5), 4), 2)
        self.assertEqual(result, 20)

    def test_add_commutative(self):
        self.assertEqual(add(20, 15), add(15, 20))

    def test_multiply_commutative(self):
        self.assertEqual(multiply(6, 8), multiply(8, 6))

    def test_return_type_add(self):
        self.assertIsInstance(add(5, 5), int)

    def test_return_type_divide(self):
        self.assertIsInstance(divide(10, 5), float)


if __name__ == "__main__":
    unittest.main(verbosity=2)