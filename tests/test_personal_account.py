from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from helpers import register_and_login_user
from locators import (
    HeaderLocators,
    MainPageLocators,
    PersonalAccountPageLocators,
)


class TestPersonalAccount:
    def test_open_personal_account(self, driver):
        register_and_login_user(driver)

        driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                PersonalAccountPageLocators.PROFILE_LINK
            )
        )

        assert driver.find_element(*PersonalAccountPageLocators.PROFILE_LINK).is_displayed()

    def test_go_to_constructor_from_personal_account_by_constructor_button(self, driver):
        register_and_login_user(driver)

        driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                PersonalAccountPageLocators.PROFILE_LINK
            )
        )

        driver.find_element(*HeaderLocators.CONSTRUCTOR_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                MainPageLocators.CONSTRUCTOR_TITLE
            )
        )

        assert driver.find_element(*MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()

    def test_go_to_constructor_from_personal_account_by_logo(self, driver):
        register_and_login_user(driver)

        driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                PersonalAccountPageLocators.PROFILE_LINK
            )
        )

        driver.find_element(*HeaderLocators.STELLAR_BURGERS_LOGO).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                MainPageLocators.CONSTRUCTOR_TITLE
            )
        )

        assert driver.find_element(*MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()