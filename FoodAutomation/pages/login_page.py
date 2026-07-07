import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class foodlog:

    def __init__(self,driver):
        self.driver=driver

    def openlog(self):

        loginbtn=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.ID,'navLoginBtn'))
        )
        loginbtn.click()
        time.sleep(5)


    def login(self,email,password):

        self.driver.find_element(By.ID,'email').send_keys(email)
        self.driver.find_element(By.ID,'password').send_keys(password)
           
        logbtn=WebDriverWait(self.driver,10).until(
        EC.element_to_be_clickable((By.CLASS_NAME,'btn-login'))
        )
        logbtn.click()
