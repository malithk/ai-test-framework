from datetime import datetime
from pathlib import Path
from typing import Generator

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.webdriver import WebDriver


SCREENSHOT_DIR = Path("screenshots")


def pytest_addoption(parser: pytest.Parser) -> None:
    """
    Add custom command-line options to pytest.
    """

    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run Chrome with a visible browser window.",
    )


@pytest.fixture
def driver(
    request: pytest.FixtureRequest,
) -> Generator[WebDriver, None, None]:
    """
    Create and close a Chrome WebDriver instance for each test.
    """

    options = Options()

    headed = request.config.getoption("--headed")

    if not headed:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)

    browser.set_page_load_timeout(30)
    browser.implicitly_wait(0)

    yield browser

    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(
    item: pytest.Item,
    call: pytest.CallInfo[None],
):
    """
    Capture a screenshot when a test fails during its execution phase.
    """

    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return

    if not report.failed:
        return

    # Only pytest.Function objects provide fixture arguments.
    if not isinstance(item, pytest.Function):
        return

    browser = item.funcargs.get("driver")

    if not isinstance(browser, WebDriver):
        return

    SCREENSHOT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    safe_test_name = (
        item.name
        .replace("/", "_")
        .replace("\\", "_")
        .replace(":", "_")
    )

    screenshot_path = (
        SCREENSHOT_DIR
        / f"{safe_test_name}_{timestamp}.png"
    )

    try:
        browser.save_screenshot(str(screenshot_path))
        print(f"\nFailure screenshot saved: {screenshot_path}")

    except Exception as exc:
        print(f"\nUnable to save failure screenshot: {exc}")