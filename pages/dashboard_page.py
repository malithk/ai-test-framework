from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage, Locator


class DashboardPage(BasePage):
    DASHBOARD_HEADING: Locator = (
        By.XPATH,
        "//h6[text()='Dashboard']",
    )

    USER_DROPDOWN: Locator = (
        By.CLASS_NAME,
        "oxd-userdropdown-tab",
    )

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        super().__init__(driver, timeout)

    def is_dashboard_displayed(self) -> bool:
        """
        Return True when the dashboard heading is visible.
        """
        return self.is_visible(self.DASHBOARD_HEADING)

    def wait_for_dashboard(self) -> None:
        """
        Wait until the dashboard page is loaded.
        """
        self.wait_for_url_contains("/dashboard")
        self.visible(self.DASHBOARD_HEADING)