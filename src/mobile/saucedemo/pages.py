from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class LoginPage:
    URL = 'https://www.saucedemo.com/'
    USERNAME = (By.CSS_SELECTOR, "[data-test='username']")
    PASSWORD = (By.CSS_SELECTOR, "[data-test='password']")
    LOGIN = (By.CSS_SELECTOR, "[data-test='login-button']")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

    def enter_username(self, username):
        field = self.wait.until(EC.element_to_be_clickable(self.USERNAME))
        field.send_keys(username)

    def enter_password(self, password):
        field = self.wait.until(EC.element_to_be_clickable(self.PASSWORD))
        field.send_keys(password)

    def tap_login(self):
        button = self.wait.until(EC.element_to_be_clickable(self.LOGIN))
        button.click()

    def error_text(self):
        message = self.wait.until(EC.element_to_be_clickable(self.ERROR))
        return message.text

class ProductsPage:
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)

    def title_text(self):
        title = self.wait.until(EC.element_to_be_clickable(self.TITLE))
        return title.text
















