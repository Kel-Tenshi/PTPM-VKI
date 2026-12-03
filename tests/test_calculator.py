import unittest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.calculator_page import CalculatorPage


class CalculatorTests(unittest.TestCase):
    def setUp(self):
        options = Options()
        # Окно скрыто
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        self.driver = webdriver.Chrome(options=options)
        self.calculator = CalculatorPage(self.driver)

    def tearDown(self):
        self.driver.quit()

    def _calculate(self, first, operation, second):
        self.calculator.enter_first_number(first)
        self.calculator.enter_second_number(second)
        self.calculator.select_operation(operation)
        return self.calculator.get_result_text().rsplit("=", 1)[1].strip()

    def _assert_result(self, first, operation, second, expected):
        actual = self._calculate(first, operation, second)
        self.assertAlmostEqual(float(actual), expected)

    def test_addition(self):
        self._assert_result(7, "+", 5, 12)

    def test_subtraction_with_negative_result(self):
        self._assert_result(3, "-", 8, -5)

    def test_multiplication_with_zero(self):
        self._assert_result(0, "*", 42, 0)

    def test_division(self):
        self._assert_result(7, "/", 2, 3.5)

    def test_division_by_zero_displays_null_in_angular_interpolation(self):
        actual = self._calculate(1, "/", 0)
        self.assertEqual(actual, "null")

    def test_decimal_and_negative_inputs(self):
        self._assert_result(-1.5, "+", 0.5, -1)

    def test_increment_and_decrement_buttons(self):
        self.calculator.increment_first_number()
        self.calculator.decrement_second_number()
        self.calculator.select_operation("+")
        self.assertEqual(self.calculator.get_result_text(), "1 + -1 = 0")

    def test_power_operation_is_not_available_in_this_ui(self):
        self.assertNotIn("**", self.calculator.get_available_operations())
        with self.assertRaisesRegex(ValueError, r"supports \*, \+, -, /"):
            self.calculator.select_operation("**")


if __name__ == "__main__":
    unittest.main()
