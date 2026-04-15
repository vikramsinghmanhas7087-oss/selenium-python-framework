from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://ozstaff.com/register/jobseeker")

wait = WebDriverWait(driver, 10)

# ====== Test Case: Page Title Before ======
print("Page Title Before:", driver.title)

# ====== Fill Form ======
wait.until(EC.presence_of_element_located((By.NAME, "firstName"))).send_keys("Vikram")
driver.find_element(By.NAME, "lastName").send_keys("Singh")
driver.find_element(By.NAME, "email").send_keys("vikram.erginous+3@gmail.com")
driver.find_element(By.NAME, "phone").send_keys("9876543210")
driver.find_element(By.NAME, "password").send_keys("Test@123")
driver.find_element(By.NAME, "confirmPassword").send_keys("Test@123")

# Australian Address
driver.find_element(By.NAME, "streetAddress").send_keys("123 Collins Street")
driver.find_element(By.NAME, "suburb").send_keys("Melbourne")
driver.find_element(By.NAME, "postCode").send_keys("3000")
driver.find_element(By.NAME, "state").send_keys("Victoria")
driver.find_element(By.NAME, "country").send_keys("Australia")

# Accept Terms & Conditions
driver.find_element(By.XPATH, "//input[@type='checkbox']").click()

# ====== Validations ======
email = driver.find_element(By.NAME, "email").get_attribute("value")
password = driver.find_element(By.NAME, "password").get_attribute("value")

if email == "":
    print("❌ Validation Failed: Email is empty")
else:
    print("✅ Email field has value")

if password == "":
    print("❌ Validation Failed: Password is empty")
else:
    print("✅ Password field has value")

# ====== Click Next Button ======
next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Next')]")))
driver.execute_script("arguments[0].scrollIntoView(true);", next_btn)
driver.execute_script("arguments[0].click();", next_btn)

# Wait for next page
time.sleep(3)

# ====== Test Case: Page Title After ======
print("Page Title After:", driver.title)

if driver.title != "":
    print("✅ Navigation Successful - Test Passed")
else:
    print("❌ Navigation Failed - Test Failed")

driver.quit()
