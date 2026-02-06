from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time, random

#TODO: Get past bot detection

options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

driver.get("https://orteil.dashnet.org/cookieclicker/")

driver.execute_script(
    "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
)

wait = WebDriverWait(driver, 20)

english_button = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'English')]"))
)

time.sleep(random.uniform(1.5, 3.0))
english_button.click()

cookie = wait.until(EC.presence_of_element_located((By.ID, "bigCookie")))

time.sleep(random.uniform(1.0, 2.0))
cookie.click()

time.sleep(10)
driver.quit()
