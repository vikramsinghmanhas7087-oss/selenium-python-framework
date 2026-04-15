
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

print("Browser opened")

driver.get("https://the-internet.herokuapp.com/login")

wait = WebDriverWait(driver, 10)

# ✅ Username
username = wait.until(
    EC.visibility_of_element_located((By.ID, "username"))
)
username.send_keys("tomsmith")

# ✅ Password
password = driver.find_element(By.ID, "password")
password.send_keys("SuperSecretPassword!")

# ✅ Login button click
login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_btn.click()

# ✅ Get message
message = wait.until(
    EC.visibility_of_element_located((By.ID, "flash"))
)

print("Login Message:", message.text)

input("Press Enter to close...")
driver.quit()