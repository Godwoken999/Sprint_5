from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from helpers import register_and_login_user
from locators import (
    HeaderLocators,
    LoginPageLocators,
    PersonalAccountPageLocators,
)


class TestLogout:
    def test_logout_from_personal_account(self, driver):
        register_and_login_user(driver)

        driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                PersonalAccountPageLocators.PROFILE_LINK
            )
        )

        driver.find_element(*PersonalAccountPageLocators.LOGOUT_BUTTON).click()

        WebDriverWait(driver, 5).until(
            expected_conditions.visibility_of_element_located(
                LoginPageLocators.LOGIN_TITLE
            )
        )

        assert driver.find_element(*LoginPageLocators.LOGIN_TITLE).is_displayed()