from collections.abc import Callable
from typing import Any

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


# Selenium locator format:
# Example: (By.NAME, "username")
Locator = tuple[str, str]


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver = driver
        self.timeout = timeout

    def wait_until(
        self,
        condition: Callable[[WebDriver], Any],
        message: str = "",
    ) -> Any:
        """
        Wait until the supplied Selenium expected condition is satisfied.
        """
        try:
            return WebDriverWait(
                self.driver,
                self.timeout,
            ).until(
                condition,
                message=message,
            )
        except TimeoutException as error:
            raise TimeoutException(
                message or "The expected condition was not satisfied."
            ) from error

    def visible(self, locator: Locator) -> WebElement:
        """
        Wait until an element is visible and return it.
        """
        return self.wait_until(
            EC.visibility_of_element_located(locator),
            message=f"Element was not visible: {locator}",
        )

    def present(self, locator: Locator) -> WebElement:
        """
        Wait until an element is present in the DOM and return it.
        """
        return self.wait_until(
            EC.presence_of_element_located(locator),
            message=f"Element was not present: {locator}",
        )

    def clickable(self, locator: Locator) -> WebElement:
        """
        Wait until an element is clickable and return it.
        """
        return self.wait_until(
            EC.element_to_be_clickable(locator),
            message=f"Element was not clickable: {locator}",
        )

    def click(self, locator: Locator) -> None:
        """
        Wait for an element and click it.
        """
        element = self.clickable(locator)
        element.click()

    def enter_text(
        self,
        locator: Locator,
        value: str,
        clear_first: bool = True,
    ) -> None:
        """
        Enter text into an input field.
        """
        element = self.visible(locator)

        if clear_first:
            element.clear()

        element.send_keys(value)

    def text(self, locator: Locator) -> str:
        """
        Return the visible text of an element.
        """
        element = self.visible(locator)
        return element.text.strip()

    def get_attribute(
        self,
        locator: Locator,
        attribute_name: str,
    ) -> str | None:
        """
        Return an element attribute value.
        """
        element = self.visible(locator)
        return element.get_attribute(attribute_name)

    def is_visible(self, locator: Locator) -> bool:
        """
        Return True if the element becomes visible.
        """
        try:
            self.visible(locator)
            return True
        except TimeoutException:
            return False

    def wait_for_url_contains(self, text: str) -> bool:
        """
        Wait until the browser URL contains the supplied text.
        """
        return bool(
            self.wait_until(
                EC.url_contains(text),
                message=f"URL did not contain: {text}",
            )
        )

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_title(self) -> str:
        return self.driver.title