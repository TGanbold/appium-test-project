import time

import pytest
from appium import webdriver
from appium.options.common import AppiumOptions

@pytest.fixture(scope="function")
def driver(request):
    options = AppiumOptions()
    options.set_capability("platformName", "Android")
    options.set_capability("automationName", "UiAutomator2")
    options.set_capability("deviceName", "emulator-5554")  # adjust if needed
    options.set_capability("appPackage", "com.wdiodemoapp")
    options.set_capability("appActivity", "com.wdiodemoapp.MainActivity")
    options.set_capability("noReset", True)

        driver = webdriver.Remote(
        command_executor="http://127.0.0.1:4723/wd/hub",
        options=options
    )

    yield driver
    time.sleep(30)

    # Take screenshot if test failed
    if request.node.rep_call.failed:
        screenshot_path = f"screenshots/{request.node.name}.png"
        driver.save_screenshot(screenshot_path)
        print(f" Screenshot saved: {screenshot_path}")
    driver.quit()

    @pytest.hookimpl(hookwrapper=True, tryfirst=True)
    def pytest_runtest_makereport(item, call):
        outcome = yield
        rep = outcome.get_result()
        setattr(item, "rep_" + rep.when, rep)