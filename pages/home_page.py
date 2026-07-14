from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):

    PROFILE = (By.XPATH, "//span[@class='oxd-userdropdown-tab']")
    LOGOUT = (By.XPATH, "//a[text()='Logout']")

    def logout(self):
        self.click_element(self.PROFILE)
        self.click_element(self.LOGOUT)