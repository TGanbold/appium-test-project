import pytest
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from PageObjects.HomePage import HomePage

def test_homepage_actions(driver):
    home = HomePage(driver)
    wait = WebDriverWait(driver, 10)

    # Navigate through bottom menu
    home.go_home()
    assert wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Home"))), "Home screen did not open"
    home.go_webview()
    assert wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Webview"))),"Webview screen did not open"
    home.go_login()
    assert wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Login"))), "Login screen did not open"
    home.go_forms()
