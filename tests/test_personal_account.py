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
from urls import MAIN_URL, REGISTER_URL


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


def test_open_personal_account(driver):
    register_and_login_user(driver)

    driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(PersonalAccountPageLocators.PROFILE_LINK)
    )

    assert driver.find_element(*PersonalAccountPageLocators.PROFILE_LINK).is_displayed()


def test_go_to_constructor_from_personal_account_by_constructor_button(driver):
    register_and_login_user(driver)

    driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(PersonalAccountPageLocators.PROFILE_LINK)
    )

    driver.find_element(*HeaderLocators.CONSTRUCTOR_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_TITLE)
    )

    assert driver.find_element(*MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()


def test_go_to_constructor_from_personal_account_by_logo(driver):
    register_and_login_user(driver)

    driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(PersonalAccountPageLocators.PROFILE_LINK)
    )

    driver.find_element(*HeaderLocators.STELLAR_BURGERS_LOGO).click()

    WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_TITLE)
    )

    assert driver.find_element(*MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()