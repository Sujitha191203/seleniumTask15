from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    USERNAME = (By.XPATH,"//input[@name='username']")
    PASSWORD = (By.XPATH,"//input[@name='password']")
    LOGIN = (By.XPATH, "//button[@type='submit']")

    def login(self, username, password):
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)
        self.click_element(self.LOGIN)