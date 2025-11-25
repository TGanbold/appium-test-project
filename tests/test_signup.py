import pytest
from PageObjects.SignupPage import SignupPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_signup(driver):
    signup_page = SignupPage(driver)

    # Navigate to signup
    signup_page.open_signup()

    # Fill form
    signup_page.enter_email("gantsogsw@gmail.com")
    signup_page.enter_password("123Pass1!")
    signup_page.enter_repeat_password("123Pass1!")

    # Verify signup button is present
    wait = WebDriverWait(driver, 10)
    btn = wait.until(EC.presence_of_element_located(signup_page.final_signup_btn))
    assert btn.is_displayed()

    signup_page.submit()