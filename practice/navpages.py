import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()
driver.maximize_window()

driver.get(url="http://127.0.0.1:5000/home")
time.sleep(5)

contact=WebDriverWait(driver,10).until(
EC.element_to_be_clickable((By.XPATH,'//*[@id="navLinks"]/a[4]'))
)
contact.click()
time.sleep(2)

# this back and forward function is used to step back to the previous page, and to the next page in the browser.

driver.back()
time.sleep(2)

driver.forward()
time.sleep(2)

# this refresh function used to refresh the browser.

driver.refresh()
time.sleep(2)