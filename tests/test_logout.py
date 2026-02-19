from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import locators


class TestLogout:

    def test_user_login(self, driver, existing_user):

        # Logout пользователя
        # Что нужно сделать:
        # Авторизоваться под заранее созданным пользователем.
        # Нажать кнопку «Выйти».

        # Проверить: аватар пользователя и имя User больше не отображается в правом верхнем углу около
        # кнопки «Разместить объявление», там теперь отображается кнопка «Вход и регистрация».

        driver.find_element(
            By.XPATH, locators.button_login_and_registration).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.header_login)))
        driver.find_element(By.XPATH, locators.input_email).send_keys(
            existing_user['email'])
        driver.find_element(By.XPATH, locators.input_password).send_keys(
            existing_user['password'])
        driver.find_element(By.XPATH, locators.button_login).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.button_log_out)))
        driver.find_element(By.XPATH, locators.button_log_out).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.button_login_and_registration)))

        assert driver.find_element(
            By.XPATH, locators.button_login_and_registration).text == 'Вход и регистрация'
