from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from data import UserData, generate_email
from locators import RegistrationPageLocators, LoginPageLocators
from urls import REGISTER_URL


class TestRegistration:
    def test_successful_registration(self, driver):
        driver.get(REGISTER_URL)

        email = generate_email()

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(RegistrationPageLocators.REGISTRATION_TITLE)
        )

        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(UserData.NAME)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(UserData.PASSWORD)
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_TITLE)
        )

        assert driver.find_element(*LoginPageLocators.LOGIN_TITLE).is_displayed()

    def test_registration_with_invalid_password(self, driver):
        driver.get(REGISTER_URL)

        email = generate_email()

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(RegistrationPageLocators.REGISTRATION_TITLE)
        )

        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(UserData.NAME)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(UserData.INVALID_PASSWORD)
        driver.find_element(*RegistrationPageLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(RegistrationPageLocators.INCORRECT_PASSWORD_ERROR)
        )

        assert driver.find_element(*RegistrationPageLocators.INCORRECT_PASSWORD_ERROR).is_displayed()