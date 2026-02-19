from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import locators


class TestLogin:

    def test_user_login(self, driver, existing_user):

        # Login пользователя
        # Что нужно сделать:
        # Нажать кнопку «Вход и регистрация».
        # Заполнить все поля формы авторизации и нажать кнопку «Войти».

        # Проверить: произошёл переход на главную страницу,
        # в правом верхнем углу около кнопки «Разместить объявление» отображается аватар пользователя и имя User.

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

        assert driver.find_element(
            By.XPATH, locators.user_name).text == 'User.'

        assert driver.find_element(By.XPATH, locators.user_avatar) != None
