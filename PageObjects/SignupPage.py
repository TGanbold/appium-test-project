import time

from selenium.webdriver.common.by import By

class SignupPage:
    def __init__(self, driver):
        self.driver = driver
        self.login_menu = (By.XPATH, '(//android.widget.TextView[@text="Login"])')
        self.signup_button = (By.XPATH, '//android.widget.TextView[@text="Sign up"]')
        self.email_field = (By.XPATH, '//android.widget.EditText[@content-desc="input-email"]')
        self.password_field = (By.XPATH, '//android.widget.EditText[@content-desc="input-password"]')
        self.repeat_password_field = (By.XPATH, '//android.widget.EditText[@content-desc="input-repeat-password"]')
        self.final_signup_btn = (By.XPATH, '//android.widget.TextView[@text="SIGN UP"]')

    def open_signup(self):
        self.driver.find_element(*self.login_menu).click()
        time.sleep(10)
        self.driver.find_element(*self.signup_button).click()

    def enter_email(self, email):
        self.driver.find_element(*self.email_field).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.password_field).send_keys(password)

    def enter_repeat_password(self, password):
        self.driver.find_element(*self.repeat_password_field).send_keys(password)

    def submit(self):
        self.driver.find_element(*self.final_signup_btn).click()