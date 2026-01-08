from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InventoryPage(BasePage):
    URL_PART = "inventory.html"

    TITLE = (By.CLASS_NAME, "title")  # "Products"
    INVENTORY_CONTAINER = (By.ID, "inventory_container")

    def wait_opened(self) -> None:
        self.wait.until(EC.url_contains(self.URL_PART))
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))

    def title_text(self) -> str:
        return self.driver.find_element(*self.TITLE).text
