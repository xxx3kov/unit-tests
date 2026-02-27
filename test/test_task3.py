from time import sleep

from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import pytest


@pytest.fixture
def driver():
    driver = Chrome()
    yield driver
    driver.quit()


def test_yandex_auth_logic(driver):
    driver.get("https://passport.yandex.ru/auth/")
    more_options_button = driver.find_element(
        By.CSS_SELECTOR, '[data-testid="split-add-user-more-button"]'
    )
    more_options_button.click()
    login_method_button = driver.find_element(
        By.CSS_SELECTOR, '[data-testid="menu-option-switchToLogin"]'
    )
    login_method_button.click()
    login_input = driver.find_element(
        By.CSS_SELECTOR, '[data-testid="text-field-input"]'
    )
    login_input.send_keys("czarsanya2016")
    submit_login_button = driver.find_element(
        By.CSS_SELECTOR, '[data-testid="split-add-user-next-login"]'
    )
    submit_login_button.click()
    sleep(5)
    qr_code = driver.find_element(By.CSS_SELECTOR, ".QrComponent-image")
    assert qr_code.is_displayed()


def test_yandex_auth_wrong_login(driver):
    driver.get("https://passport.yandex.ru/auth/")
    more_options_button = driver.find_element(
        By.CSS_SELECTOR, '[data-testid="split-add-user-more-button"]'
    )
    more_options_button.click()
    login_method_button = driver.find_element(
        By.CSS_SELECTOR, '[data-testid="menu-option-switchToLogin"]'
    )
    login_method_button.click()
    login_input = driver.find_element(
        By.CSS_SELECTOR, '[data-testid="text-field-input"]'
    )
    login_input.send_keys("несуществующий")
    submit_login_button = driver.find_element(
        By.CSS_SELECTOR, '[data-testid="split-add-user-next-login"]'
    )
    submit_login_button.click()
    sleep(5)
    error_input = driver.find_element(By.CSS_SELECTOR, '[data-testid="error-message"]')
    assert error_input.is_displayed()
