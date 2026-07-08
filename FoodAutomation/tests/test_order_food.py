from utils.driver import get_driver
from pages.login_page import foodlog
from pages.menu_page import foodorder
from pages.cart_page import finalcart

driver=get_driver()


pagelogin=foodlog(driver)
pagemenu=foodorder(driver)
pagecart=finalcart(driver)

pagelogin.openlog()
pagelogin.login(
        "strike77@gmail.com",
        "strike77@"
    )
pagemenu.menu()
pagemenu.search("Chicken Biryani")
pagemenu.quantity()
pagemenu.order()

pagecart.floatcart()
pagecart.pay()

driver.quit()