"""Page Object for the locally downloaded AngularJS calculator."""

from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class CalculatorPage:

    _FIRST_NUMBER = (By.CSS_SELECTOR, 'input[ng-model="a"]')
    _SECOND_NUMBER = (By.CSS_SELECTOR, 'input[ng-model="b"]')
    _OPERATION = (By.CSS_SELECTOR, 'select[ng-model="operation"]')
    _RESULT = (By.CSS_SELECTOR, "b.result")
    _INCREMENT_FIRST = (
        By.XPATH,
        '//tr[td[normalize-space()="a ="]]//button[normalize-space()="+1"]',
    )
    _DECREMENT_FIRST = (
        By.XPATH,
        '//tr[td[normalize-space()="a ="]]//button[normalize-space()="-1"]',
    )
    _INCREMENT_SECOND = (
        By.XPATH,
        '//tr[td[normalize-space()="b ="]]//button[normalize-space()="+1"]',
    )
    _DECREMENT_SECOND = (
        By.XPATH,
        '//tr[td[normalize-space()="b ="]]//button[normalize-space()="-1"]',
    )
    _SUPPORTED_OPERATIONS = {"+", "-", "*", "/"}

    def __init__(self, driver, url=None, timeout=5):
        self._driver = driver
        self._timeout = timeout
        if url is None:
            local_page = (
                Path(__file__).resolve().parents[1]
                / "simple-calculator-local"
                / "index.html"
            )
            url = local_page.as_uri()
        self._driver.get(url)
        WebDriverWait(self._driver, self._timeout).until(
            EC.visibility_of_element_located(self._FIRST_NUMBER)
        )
        WebDriverWait(self._driver, self._timeout).until(
            lambda driver: driver.find_element(*self._RESULT).text.strip()
            == "0 + 0 = 0"
        )

    def _set_number(self, locator, value):
        field = WebDriverWait(self._driver, self._timeout).until(
            EC.element_to_be_clickable(locator)
        )
        field.clear()
        field.send_keys(str(value))

    def enter_first_number(self, number):
        self._set_number(self._FIRST_NUMBER, number)

    def enter_second_number(self, number):
        self._set_number(self._SECOND_NUMBER, number)

    def select_operation(self, operation):
        if operation not in self._SUPPORTED_OPERATIONS:
            supported = ", ".join(sorted(self._SUPPORTED_OPERATIONS))
            raise ValueError(
                f"Unsupported operation {operation!r}; this UI supports {supported}"
            )
        select = WebDriverWait(self._driver, self._timeout).until(
            EC.element_to_be_clickable(self._OPERATION)
        )
        Select(select).select_by_value(operation)

    def get_available_operations(self):
        select = WebDriverWait(self._driver, self._timeout).until(
            EC.presence_of_element_located(self._OPERATION)
        )
        return [option.get_attribute("value") for option in Select(select).options]

    def increment_first_number(self):
        self._driver.find_element(*self._INCREMENT_FIRST).click()

    def decrement_first_number(self):
        self._driver.find_element(*self._DECREMENT_FIRST).click()

    def increment_second_number(self):
        self._driver.find_element(*self._INCREMENT_SECOND).click()

    def decrement_second_number(self):
        self._driver.find_element(*self._DECREMENT_SECOND).click()

    def get_result_text(self):
        result = WebDriverWait(self._driver, self._timeout).until(
            EC.visibility_of_element_located(self._RESULT)
        )
        WebDriverWait(self._driver, self._timeout).until(
            lambda driver: "{{" not in driver.find_element(*self._RESULT).text
        )
        return result.text.strip()
