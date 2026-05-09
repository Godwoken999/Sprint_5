from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import MainPageLocators, ConstructorPageLocators
from urls import MAIN_URL


class TestConstructor:
    def test_go_to_sauces_section(self, driver):
        driver.get(MAIN_URL)

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_TITLE)
        )

        driver.find_element(*ConstructorPageLocators.SAUCES_TAB).click()

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(ConstructorPageLocators.ACTIVE_SAUCES_TAB)
        )

        assert driver.find_element(*ConstructorPageLocators.ACTIVE_SAUCES_TAB).is_displayed()

    def test_go_to_fillings_section(self, driver):
        driver.get(MAIN_URL)

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_TITLE)
        )

        driver.find_element(*ConstructorPageLocators.FILLINGS_TAB).click()

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(ConstructorPageLocators.ACTIVE_FILLINGS_TAB)
        )

        assert driver.find_element(*ConstructorPageLocators.ACTIVE_FILLINGS_TAB).is_displayed()

    def test_go_to_buns_section(self, driver):
        driver.get(MAIN_URL)

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_TITLE)
        )

        driver.find_element(*ConstructorPageLocators.SAUCES_TAB).click()

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(ConstructorPageLocators.ACTIVE_SAUCES_TAB)
        )

        driver.find_element(*ConstructorPageLocators.BUNS_TAB).click()

        WebDriverWait(driver, 5).until(
        expected_conditions.visibility_of_element_located(ConstructorPageLocators.ACTIVE_BUNS_TAB)
        )

        assert driver.find_element(*ConstructorPageLocators.ACTIVE_BUNS_TAB).is_displayed()