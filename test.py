from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Setup
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
driver.get("https://practicetestautomation.com/practice-test-login/")

# Action
driver.find_element(By.ID, "username").send_keys("student")
driver.find_element(By.ID, "password").send_keys("Password123")
driver.find_element(By.ID, "submit").click()

time.sleep(2)

# Validation
expected_url = "https://practicetestautomation.com/logged-in-successfully/"
assert driver.current_url == expected_url, "❌ Login Test Failed"

print("✅ Login Test Passed")

# Teardown
driver.quit()

