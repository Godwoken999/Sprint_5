from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from data import UserData, generate_email
from locators import (
    HeaderLocators,
    MainPageLocators,
    RegistrationPageLocators,
    LoginPageLocators,
    ForgotPasswordPageLocators,
)
from urls import MAIN_URL, REGISTER_URL, FORGOT_PASSWORD_URL


def register_user(driver):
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

    return email


def login(driver, email):
    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_TITLE)
    )

    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(UserData.PASSWORD)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
    )


def test_login_by_main_page_login_button(driver):
    email = register_user(driver)

    driver.get(MAIN_URL)
    driver.find_element(*MainPageLocators.LOGIN_TO_ACCOUNT_BUTTON).click()

    login(driver, email)

    assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()


def test_login_by_personal_account_button(driver):
    email = register_user(driver)

    driver.get(MAIN_URL)
    driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

    login(driver, email)

    assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()


def test_login_from_registration_form(driver):
    email = register_user(driver)

    driver.get(REGISTER_URL)
    driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()

    login(driver, email)

    assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()


def test_login_from_forgot_password_form(driver):
    email = register_user(driver)

    driver.get(FORGOT_PASSWORD_URL)
    driver.find_element(*ForgotPasswordPageLocators.LOGIN_LINK).click()

    login(driver, email)

    assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()