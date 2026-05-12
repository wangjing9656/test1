from time import sleep

from selenium.webdriver.common.by import By

class CheckoutPage:
    def __init__(self,driver):
        self.driver=driver

    def checkout(self,first_name,last_name,zip):
        self.driver.find_element(By.ID,"first-name").send_keys(first_name)
        sleep(1)
        self.driver.find_element(By.ID,"last-name").send_keys(last_name)
        sleep(1)
        self.driver.find_element(By.ID,"postal-code").send_keys(zip)
        sleep(1)
        self.driver.find_element(By.ID,"continue").click()
        sleep(1)
        self.driver.find_element(By.ID, "finish").click()

    def checkout_assert(self):
        return self.driver.find_element(By.CSS_SELECTOR, 'h2[data-test="complete-header"]').text

