import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver

def get_driver():
    
    driver=webdriver.Chrome()
    driver.get(url="http://127.0.0.1:5000/menu")
    driver.maximize_window()
    return driver







class foodlog:

    def __init__(self,driver):
        self.driver=driver

    def openlog(self):

        loginbtn=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.ID,'navLoginBtn'))
        )
        loginbtn.click()
        time.sleep(2)


    def login(self,email,password):

        self.driver.find_element(By.ID,'email').send_keys(email)
        self.driver.find_element(By.ID,'password').send_keys(password)
           
        logbtn=WebDriverWait(self.driver,10).until(
        EC.element_to_be_clickable((By.CLASS_NAME,'btn-login'))
        )
        logbtn.click()

class foodorder:
    def __init__(self,driver):
        self.driver=driver

    def menu(self):
        menubtn=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.CLASS_NAME,'btn-menu'))
        )
        menubtn.click()

    def search(self,food):
        searchbar=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.ID,'searchInput'))
        )
        searchbar.click()
        searchbar.send_keys(food)

    def quantity(self):
        quaninc=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.XPATH,'//*[@id="menuGrid"]/div[8]/div/div[1]/div/button[2]'))
        )
        quaninc.click()

    def order(self):
        orderfood=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.XPATH,'//*[@id="menuGrid"]/div[8]/div/div[3]/button'))
        )
        orderfood.click()



             
        