import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

VALID_USER = "standard_user"
VALID_PASS = "secret_sauce"


class TestNavigation:

    def test_products_page_loads(self, driver):
        """Test that products page loads after login"""
        login = LoginPage(driver)
        login.open()
        login.login(VALID_USER, VALID_PASS)

        inventory = InventoryPage(driver)
        title = inventory.get_page_title()

        assert title == "Products", f"FAIL: Products page not loaded. Got: '{title}'"
        print("\n✅ PASS: Products page loaded successfully")

    def test_add_item_to_cart(self, driver):
        """Test adding a product to the cart"""
        login = LoginPage(driver)
        login.open()
        login.login(VALID_USER, VALID_PASS)

        inventory = InventoryPage(driver)
        inventory.add_backpack_to_cart()

        count = inventory.get_cart_count()

        assert count == "1", f"FAIL: Expected cart count 1, got '{count}'"
        print("\n✅ PASS: Item added to cart successfully")

    def test_cart_navigation(self, driver):
        """Test clicking cart icon navigates to cart page"""
        login = LoginPage(driver)
        login.open()
        login.login(VALID_USER, VALID_PASS)

        inventory = InventoryPage(driver)
        inventory.add_backpack_to_cart()
        inventory.go_to_cart()

        current_url = driver.current_url
        assert "cart" in current_url, f"FAIL: Not on cart page. URL: {current_url}"
        print("\n✅ PASS: Cart navigation successful")