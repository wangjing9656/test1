from selenium.webdriver.common.by import By
from time import sleep
class InventoryPage:
    def __init__(self,driver):
        self.driver=driver

    def inventory_page(self):
        self.driver.get("https://www.saucedemo.com/inventory.html")
        self.driver.find_element(By.ID,"add-to-cart-sauce-labs-backpack").click()
        sleep(1)
        self.driver.find_element(By.CSS_SELECTOR,".shopping_cart_link").click()
        sleep(1)
        self.driver.find_element(By.ID, "checkout").click()
        sleep(1)
