import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("username,password,expected", [
    ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ("wrong", "wrong", "Your username is invalid!"),
])

def test_login(driver, username, password, expected):
    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)

    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    message = login.get_message()

    assert expected in message