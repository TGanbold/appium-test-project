from appium.webdriver.common.appiumby import AppiumBy

class HomePage:
    def __init__(self, driver):
        self.driver = driver

        # Bottom nav buttons
        self.btn_home = (AppiumBy.ACCESSIBILITY_ID, "Home")
        self.btn_webview = (AppiumBy.ACCESSIBILITY_ID, "Webview")
        self.btn_login = (AppiumBy.ACCESSIBILITY_ID, "Login")
        self.btn_forms = (AppiumBy.ACCESSIBILITY_ID, "Forms")

    # Bottom nav actions
    def go_home(self):
        self.driver.find_element(*self.btn_home).click()

    def go_webview(self):
        self.driver.find_element(*self.btn_webview).click()

    def go_login(self):
        self.driver.find_element(*self.btn_login).click()

    def go_forms(self):
        self.driver.find_element(*self.btn_forms).click()

