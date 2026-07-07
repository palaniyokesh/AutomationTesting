# Automating the food campus bites food pre-order system with selenium software.
# importing all the requirements for the automation.

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# this will open the browser.

driver=webdriver.Chrome()

# this will make the window in maximum size of the display.

driver.maximize_window()

# navigation for the website we going to automate.

driver.get(url="http://127.0.0.1:5000/home")
time.sleep(3)

# There are mainly for locators the are (XPATH,ID,CSS_SELECTOR,NAME).
# by using the XPATH we are clicking the login btn.

login_btn=WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable(
    (By.XPATH,'//*[@id="navLoginBtn"]')
)
)
login_btn.click()
time.sleep(3)

# after signup automating to the signup page.

signup=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable(
    (By.XPATH,'/html/body/div[3]/div[1]/a')
)
)
signup.click()
time.sleep(3)

# after reaching the signup page using the "find_element",and ID of the inputs
# filling the signup page with the requirements such as name ,email,password,etc...

driver.find_element(By.ID,"name").send_keys("crstrike")
driver.find_element(By.ID,"email").send_keys("strike77@gmail.com")
driver.find_element(By.ID,"password").send_keys("strike77@")
driver.find_element(By.ID,"confirmPassword").send_keys("strike77@")

# creating the account.

createacc=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable(
        (By.XPATH,'//*[@id="signupForm"]/button')
    )
)
createacc.click()
time.sleep(3)

# after creating the account went to the login and login via the registerd id and passswords.

driver.find_element(By.ID,"email").send_keys("strike77@gmail.com")
driver.find_element(By.ID,"password").send_keys("strike77@")

loginacc=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable(
    (By.XPATH,'//*[@id="loginForm"]/button')
    )
)

loginacc.click()
time.sleep(3)

# clicking the menu

menuview=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable(
    (By.XPATH,'/html/body/section/div[1]/button'))
)

menuview.click()
time.sleep(3)

# searching the specific food item.

search=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable(
    (By.XPATH,'//*[@id="searchInput"]'))
)

search.click()

driver.find_element(By.ID,"searchInput").send_keys("Chicken Biryani")

# increasing the quantity and ordering the food. 

quantity=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable(
    (By.XPATH,'//*[@id="menuGrid"]/div[8]/div/div[1]/div/button[2]'))
)
quantity.click()

order=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable(
    (By.XPATH,'//*[@id="menuGrid"]/div[8]/div/div[3]/button'))
)
order.click()
time.sleep(3)

# go to cart and start payment.

cart=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((
    By.XPATH,'//*[@id="floatingCart"]/i'
    ))
)
cart.click()
time.sleep(3)

payment=WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((
        By.XPATH,'//*[@id="cartModal"]/div/div[3]/button'
    ))
)
payment.click()
time.sleep(10)

