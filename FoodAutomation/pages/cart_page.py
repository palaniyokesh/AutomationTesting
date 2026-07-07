import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class finalcart:

    def __init__(self,driver):
        self.driver=driver

    def floatcart(self):

        cart=WebDriverWait(self.driver,10).until(
        EC.element_to_be_clickable((By.CLASS_NAME,'floating-cart'))
        )
        cart.click()

    def pay(self):

        payment=WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.CLASS_NAME,'upi-pay-btn'))
        )
        payment.click()

        alert=WebDriverWait(self.driver,10).until(
            EC.alert_is_present()
        )

        alert.accept()
        time.sleep(5)

      
