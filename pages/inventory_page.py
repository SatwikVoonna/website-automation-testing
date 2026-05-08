from selenium.webdriver.common.by import By

class InventoryPage:
    # Locators
    PAGE_TITLE      = (By.CLASS_NAME, "title")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']")
    CART_BADGE      = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON       = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver

    def get_page_title(self):
        return self.driver.find_element(*self.PAGE_TITLE).text

    def add_backpack_to_cart(self):
        self.driver.find_element(*self.ADD_TO_CART_BTN).click()

    def get_cart_count(self):
        return self.driver.find_element(*self.CART_BADGE).text

    def go_to_cart(self):
        self.driver.find_element(*self.CART_ICON).click()