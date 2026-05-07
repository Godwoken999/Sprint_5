from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from data import UserData, generate_email
from locators import (
    HeaderLocators,
    MainPageLocators,
    RegistrationPageLocators,
    LoginPageLocators,
    PersonalAccountPageLocators,
)
from urls import REGISTER_URL


def register_and_login_user(driver):
    email = generate_email()

    driver.get(REGISTER_URL)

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

    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(UserData.PASSWORD)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
    )


def test_logout_from_personal_account(driver):
    register_and_login_user(driver)

    driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(PersonalAccountPageLocators.PROFILE_LINK)
    )

    driver.find_element(*PersonalAccountPageLocators.LOGOUT_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_TITLE)
    )

    assert driver.find_element(*LoginPageLocators.LOGIN_TITLE).is_displayed()