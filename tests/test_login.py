from helpers import register_user, login_user
from locators import (
    HeaderLocators,
    MainPageLocators,
    RegistrationPageLocators,
    ForgotPasswordPageLocators,
)
from urls import MAIN_URL, REGISTER_URL, FORGOT_PASSWORD_URL


class TestLogin:
    def test_login_by_main_page_login_button(self, driver):
        email = register_user(driver)

        driver.get(MAIN_URL)
        driver.find_element(*MainPageLocators.LOGIN_TO_ACCOUNT_BUTTON).click()

        login_user(driver, email)

        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    def test_login_by_personal_account_button(self, driver):
        email = register_user(driver)

        driver.get(MAIN_URL)
        driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

        login_user(driver, email)

        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    def test_login_from_registration_form(self, driver):
        email = register_user(driver)

        driver.get(REGISTER_URL)
        driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()

        login_user(driver, email)

        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    def test_login_from_forgot_password_form(self, driver):
        email = register_user(driver)

        driver.get(FORGOT_PASSWORD_URL)
        driver.find_element(*ForgotPasswordPageLocators.LOGIN_LINK).click()

        login_user(driver, email)

        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()