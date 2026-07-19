from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage, Locator


class LoginPage(BasePage):
    LOGIN_URL = (
        "https://opensource-demo.orangehrmlive.com/"
        "web/index.php/auth/login"
    )

    USERNAME_INPUT: Locator = (
        By.NAME,
        "username",
    )

    PASSWORD_INPUT: Locator = (
        By.NAME,
        "password",
    )

    LOGIN_BUTTON: Locator = (
        By.XPATH,
        "//button[@type='submit']",
    )

    INVALID_CREDENTIALS_MESSAGE: Locator = (
        By.XPATH,
        "//p[contains(@class, 'oxd-alert-content-text')]",
    )

    REQUIRED_MESSAGES: Locator = (
        By.XPATH,
        "//span[contains(@class, 'oxd-input-field-error-message')]",
    )

    LOGIN_TITLE: Locator = (
        By.XPATH,
        "//h5[contains(@class, 'orangehrm-login-title')]",
    )

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        super().__init__(driver, timeout)

    def open(self) -> None:
        """
        Open the OrangeHRM login page.
        """
        self.driver.get(self.LOGIN_URL)
        self.visible(self.USERNAME_INPUT)

    def enter_username(self, username: str) -> None:
        """
        Enter the username.
        """
        self.enter_text(
            self.USERNAME_INPUT,
            username,
        )

    def enter_password(self, password: str) -> None:
        """
        Enter the password.
        """
        self.enter_text(
            self.PASSWORD_INPUT,
            password,
        )

    def click_login_button(self) -> None:
        """
        Click the Login button.
        """
        self.click(self.LOGIN_BUTTON)

    def login(
        self,
        username: str,
        password: str,
    ) -> None:
        """
        Complete the login form and submit it.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def get_invalid_credentials_message(self) -> str:
        """
        Return the invalid credentials alert message.
        """
        return self.text(
            self.INVALID_CREDENTIALS_MESSAGE
        )

    def get_required_messages(self) -> list[str]:
        """
        Return all visible Required validation messages.
        """
        elements = self.driver.find_elements(
            *self.REQUIRED_MESSAGES
        )

        messages: list[str] = []

        for element in elements:
            message = element.text.strip()

            if element.is_displayed() and message:
                messages.append(message)

        return messages

    def is_login_page_displayed(self) -> bool:
        """
        Check whether the login page is displayed.
        """
        return self.is_visible(self.LOGIN_TITLE)