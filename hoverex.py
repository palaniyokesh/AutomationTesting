import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC

def get_driver():

    driver=webdriver.Chrome()
    driver.get(url="http://127.0.0.1:5000/home")
    driver.maximize_window()
    actions=ActionChains(driver)
    return driver

class hover:
    def __init__(self,driver):
        self.driver=driver
        self.actions=ActionChains(driver)

    def hoverelement(self):  
        element=self.driver.find_element(By.CLASS_NAME,'btn-menu')
        self.actions.move_to_element(element).perform()
        time.sleep(3)

driver=get_driver()
mainhover=hover(driver)
mainhover.hoverelement()





