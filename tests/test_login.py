import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@allure.feature("Login")
@allure.story("Successful login")
def test_login_success(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    with allure.step("Open login page"):
        login.open_login()

    with allure.step("Login with valid credentials"):
        login.login("standard_user", "secret_sauce")

    with allure.step("Verify inventory page opened"):
        inventory.wait_opened()
        assert inventory.URL_PART in inventory.current_url
        assert inventory.title_text() == "Products"


@allure.feature("Login")
@allure.story("Wrong password")
def test_login_wrong_password(driver):
    login = LoginPage(driver)

    login.open_login()
    login.login("standard_user", "wrong_password")

    err = login.get_error_text()
    assert "do not match" in err.lower()


@allure.feature("Login")
@allure.story("Locked out user")
def test_login_locked_out_user(driver):
    login = LoginPage(driver)

    login.open_login()
    login.login("locked_out_user", "secret_sauce")

    err = login.get_error_text()
    assert "locked out" in err.lower()


@allure.feature("Login")
@allure.story("Empty fields")
def test_login_empty_fields(driver):
    login = LoginPage(driver)

    login.open_login()
    login.click_login()

    err = login.get_error_text()
    assert "username is required" in err.lower()


@allure.feature("Login")
@allure.story("Performance glitch user")
def test_login_performance_glitch_user(driver):
    login = LoginPage(driver)
    inventory = InventoryPage(driver)

    login.open_login()
    login.login("performance_glitch_user", "secret_sauce")

    # У этого юзера бывают задержки — у нас ожидания, не sleep
    inventory.wait_opened()
    assert inventory.URL_PART in inventory.current_url
    assert inventory.title_text() == "Products"
