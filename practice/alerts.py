#Automation of a testing webpage and handlling with the alerts.

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def get_driver():

    driver=webdriver.Chrome()
    driver.get(url="https://demo.automationtesting.in/Alerts.html")
    driver.maximize_window()
    return driver

class alert:

    def __init__(self,driver):
       self.driver=driver

    def alertopen(self):
        open=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div/div/div[1]/ul/li[3]/a'))
        )
        open.click()
        time.sleep(3)
    
    def alertstart(self):

        start=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.XPATH,'//*[@id="Textbox"]/button'))
        )
        start.click()

    def alertclick(self):
        click=WebDriverWait(self.driver,10).until(
            EC.alert_is_present()
        )
        click.accept()
        self.alertstart()

        newclick=WebDriverWait(self.driver,10).until(
            EC.alert_is_present()
        )
        newclick.dismiss()

       
        
driver=get_driver()
alertpage=alert(driver)

alertpage.alertopen()
alertpage.alertstart()
alertpage.alertclick()
time.sleep(3)



        
        


