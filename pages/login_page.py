from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')

    def open_login(self) -> None:
        self.open(self.URL)
        # Проверяем, что точно на логин-странице и поле видно
        self.wait.until(EC.visibility_of_element_located(self.USERNAME))
        assert self.current_url.rstrip("/") == self.URL.rstrip("/")

    def set_username(self, username: str) -> None:
        el = self.wait.until(EC.visibility_of_element_located(self.USERNAME))
        el.clear()
        el.send_keys(username)

    def set_password(self, password: str) -> None:
        el = self.wait.until(EC.visibility_of_element_located(self.PASSWORD))
        el.clear()
        el.send_keys(password)

    def click_login(self) -> None:
        self.driver.find_element(*self.LOGIN_BTN).click()

    def login(self, username: str, password: str) -> None:
        self.set_username(username)
        self.set_password(password)
        self.click_login()

    def get_error_text(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text
