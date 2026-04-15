from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

# ---------- Setup ----------
options = Options()
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
# options.add_argument("--headless")  # uncomment if running on server without GUI

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.maximize_window()
wait = WebDriverWait(driver, 15)

driver.get("https://ozstaff.com/login")

# ---------- Test Case 0: Before Login Title ----------
expected_before_title = "OzStaff"
if driver.title == expected_before_title:
    print(f"✅ Test 0 Passed: Title before login is '{driver.title}'")
else:
    print(f"❌ Test 0 Failed: Expected '{expected_before_title}', but got '{driver.title}'")

# ---------- Test Case 1: Empty Email + Password ----------
login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]")))
login_btn.click()

errors = driver.find_elements(By.XPATH, "//*[contains(@class,'error') or contains(@class,'alert') or contains(@class,'invalid')]")
if errors:
    print("✅ Test 1 Passed: Error message displayed for empty email+password →", [e.text for e in errors if e.text.strip()])
else:
    print("❌ Test 1 Failed: No error message found")

# ---------- Test Case 2: Empty Password ----------
email_input = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Email']")))
email_input.clear()
email_input.send_keys("vikram.erginous+3@gmail.com")

login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]")))
login_btn.click()

errors = driver.find_elements(By.XPATH, "//*[contains(@class,'error') or contains(@class,'alert') or contains(@class,'invalid')]")
if errors:
    print("✅ Test 2 Passed: Error message displayed for empty password →", [e.text for e in errors if e.text.strip()])
else:
    print("❌ Test 2 Failed: No error message found")

# ---------- Test Case 3: Successful Login ----------
email_input = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Email']")))
email_input.clear()
email_input.send_keys("vikram.erginous+3@gmail.com")

password_input = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Password']")))
password_input.clear()
password_input.send_keys("123456")

login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]")))
login_btn.click()

# ---------- Test Case 4: After Login Title ----------
expected_after_title = "OzStaff Employer"
try:
    wait.until(EC.title_is(expected_after_title))
    if driver.title == expected_after_title:
        print(f"✅ Test 4 Passed: Title after login is '{driver.title}'")
    else:
        print(f"❌ Test 4 Failed: Expected '{expected_after_title}', but got '{driver.title}'")
except:
    print("❌ Test 4 Failed: Page title did not change after login")

# ---------- Teardown ----------
driver.quit()
