import time
from selenium import webdriver

def get_driver():
    
    driver=webdriver.Chrome()
    driver.get(url="http://127.0.0.1:5000/home")
    driver.maximize_window()
    return driver