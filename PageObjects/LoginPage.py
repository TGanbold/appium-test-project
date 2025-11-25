from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

        # Login screen elements
        self.input_email = (AppiumBy.ACCESSIBILITY_ID, "input-email")
        self.input_password = (AppiumBy.ACCESSIBILITY_ID, "input-password")
        self.btn_login = (AppiumBy.XPATH, '//android.widget.TextView[@text="Login"][@index="2"]')
        self.error_message = (AppiumBy.XPATH, '//android.widget.TextView[contains(@text,"invalid")]')  # optional

    # Actions
    def enter_email(self, email):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.input_email)
        ).send_keys(email)

    def enter_password(self, password):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.input_password)
        ).send_keys(password)

    def tap_login(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.btn_login)
        ).click()

    # Optional: verify error message
    def get_error_message(self):
        return WebDriverWait(self.driver, 5).until(
            EC.presence_of_element_located(self.error_message)
        ).text