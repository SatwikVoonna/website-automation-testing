import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

VALID_USER   = "standard_user"
VALID_PASS   = "secret_sauce"
INVALID_PASS = "wrong_password"
LOCKED_USER  = "locked_out_user"


class TestLogin:

    def test_valid_login(self, driver):
        """Test successful login with valid credentials"""
        login = LoginPage(driver)
        login.open()
        login.login(VALID_USER, VALID_PASS)

        inventory = InventoryPage(driver)
        title = inventory.get_page_title()

        assert title == "Products", f"FAIL: Expected 'Products' but got '{title}'"
        print("\n✅ PASS: Valid login successful")

    def test_invalid_password(self, driver):
        """Test login with wrong password shows error"""
        login = LoginPage(driver)
        login.open()
        login.login(VALID_USER, INVALID_PASS)

        error = login.get_error_message()

        assert "Username and password do not match" in error, \
            f"FAIL: Unexpected error message: '{error}'"
        print("\n✅ PASS: Invalid password error detected correctly")

    def test_locked_out_user(self, driver):
        """Test that locked out user sees appropriate error"""
        login = LoginPage(driver)
        login.open()
        login.login(LOCKED_USER, VALID_PASS)

        error = login.get_error_message()

        assert "locked out" in error.lower(), \
            f"FAIL: Expected locked out message but got: '{error}'"
        print("\n✅ PASS: Locked out user error detected correctly")

    def test_empty_credentials(self, driver):
        """Test login with empty fields"""
        login = LoginPage(driver)
        login.open()
        login.click_login()

        error = login.get_error_message()

        assert "Username is required" in error, \
            f"FAIL: Expected username required error but got: '{error}'"
        print("\n✅ PASS: Empty credentials error detected correctly")