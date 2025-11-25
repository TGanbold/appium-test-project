import pytest
from PageObjects.LoginPage import LoginPage
from PageObjects.HomePage import HomePage
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_success(driver):
    home = HomePage(driver)
    login = LoginPage(driver)

    # Go to login screen
    home.go_login()

    # Enter credentials
    login.enter_email("gantsogsw.@gmail.com")
    login.enter_password("123Pass1!")
    login.tap_login()


    home_btn = (AppiumBy.ACCESSIBILITY_ID, "Home")
    assert WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(home_btn)
    ), "Login failed or Home button not visible"

def test_login_invalid(driver):
    home = HomePage(driver)
    login = LoginPage(driver)

    # Go to login screen
    home.go_login()

    # Enter wrong credentials
    login.enter_email("wrong@gmail.com")
    login.enter_password("wrongpass")
    login.tap_login()

    # Assert error message appears
    error_text = login.get_error_message()
    assert "invalid" in error_text.lower(), f"Expected error message, got '{error_text}'"
