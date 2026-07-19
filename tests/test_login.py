import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


@pytest.mark.login
@pytest.mark.positive
def test_valid_login(driver) -> None:
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)

    login_page.open()
    login_page.login("Admin", "admin123")

    assert dashboard_page.is_dashboard_displayed(), (
        "Dashboard was not displayed after valid login."
    )


@pytest.mark.login
@pytest.mark.positive
def test_login_with_lowercase_username(driver) -> None:
    """
    OrangeHRM accepts the username 'admin' even though
    the displayed username is 'Admin'.
    """
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)

    login_page.open()
    login_page.login("admin", "admin123")

    assert dashboard_page.is_dashboard_displayed(), (
        "Dashboard was not displayed when using lowercase username."
    )


@pytest.mark.login
@pytest.mark.negative
@pytest.mark.parametrize(
    ("username", "password"),
    [
        ("InvalidAdmin", "admin123"),
        ("Admin", "wrongPassword"),
        ("InvalidAdmin", "wrongPassword"),
        ("ADMIN123", "admin123"),
        ("testuser", "testpassword"),
    ],
)
def test_invalid_credentials(
    driver,
    username: str,
    password: str,
) -> None:
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login(username, password)

    actual_message = login_page.get_invalid_credentials_message()

    assert actual_message == "Invalid credentials", (
        f"Expected 'Invalid credentials', but received "
        f"'{actual_message}' for username '{username}'."
    )


@pytest.mark.login
@pytest.mark.negative
def test_empty_username(driver) -> None:
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("", "admin123")

    required_messages = login_page.get_required_messages()

    assert len(required_messages) >= 1, (
        "Expected a required-field message for the empty username."
    )

    assert "Required" in required_messages, (
        f"Expected 'Required', but received {required_messages}."
    )


@pytest.mark.login
@pytest.mark.negative
def test_empty_password(driver) -> None:
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("Admin", "")

    required_messages = login_page.get_required_messages()

    assert len(required_messages) >= 1, (
        "Expected a required-field message for the empty password."
    )

    assert "Required" in required_messages, (
        f"Expected 'Required', but received {required_messages}."
    )


@pytest.mark.login
@pytest.mark.negative
def test_empty_username_and_password(driver) -> None:
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("", "")

    required_messages = login_page.get_required_messages()

    assert len(required_messages) == 2, (
        f"Expected two required-field messages, "
        f"but received {len(required_messages)}: {required_messages}."
    )

    assert all(
        message == "Required" for message in required_messages
    ), f"Unexpected validation messages: {required_messages}"