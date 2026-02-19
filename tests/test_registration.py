from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import test_data
import locators


class TestRegistration:

    def test_registration_new_user(self, driver, email, password):

        # Регистрация пользователя
        # Что нужно сделать:
        # Нажать кнопку «Вход и регистрация».
        # Нажать кнопку «Нет аккаунта».
        # Заполнить все поля формы регистрации и нажать кнопку «Создать аккаунт».

        # Проверить: произошёл переход на главную страницу, в правом верхнем углу около кнопки
        # «Разместить объявление» отображается аватар пользователя и имя User.

        driver.find_element(
            By.XPATH, locators.button_login_and_registration).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.header_login)))
        driver.find_element(By.XPATH, locators.button_no_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.button_register)))
        driver.find_element(
            By.XPATH, locators.input_email).send_keys(email)
        driver.find_element(
            By.XPATH, locators.input_password).send_keys(password)
        driver.find_element(
            By.XPATH, locators.input_submit_password).send_keys(password)
        driver.find_element(
            By.XPATH, locators.button_create_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.button_log_out)))

        assert driver.find_element(
            By.XPATH, locators.user_name).text == 'User.'

        assert driver.find_element(
            By.XPATH, locators.user_avatar) != None

    def test_registration_user_email_no_mask(self, driver):

        # Регистрация пользователя c email не по маске  *******@*******.***
        # Что нужно сделать:
        # Нажать кнопку «Вход и регистрация».
        # Нажать кнопку «Нет аккаунта».
        # Заполнить поле Email формы регистрации и нажать кнопку «Создать аккаунт».

        # Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка».

        driver.find_element(
            By.XPATH, locators.button_login_and_registration).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.header_login)))
        driver.find_element(By.XPATH, locators.button_no_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.button_register)))
        driver.find_element(
            By.XPATH, locators.input_email).send_keys(test_data.email_no_mask)
        driver.find_element(
            By.XPATH, locators.button_create_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.text_under_field_email_mistake)))
        elements = driver.find_elements(
            By.CLASS_NAME, locators.class_name_error_fields)

        for n in elements:
            color = n.value_of_css_property('border')
            assert color == '1px solid rgb(255, 105, 114)'

        assert driver.find_element(
            By.XPATH, locators.text_under_field_email_mistake).text == 'Ошибка'

    def test_registration_existing_user(self, driver, existing_user):

        # Регистрация уже существующего пользователя
        # Что нужно сделать:
        # Нажать кнопку «Вход и регистрация».
        # Нажать кнопку «Нет аккаунта».
        # Заполнить все поля формы регистрации данными уже существующего в системе пользователя и нажать кнопку «Создать аккаунт».

        # Проверить: поля Email, «Пароль», «Повторите пароль» выделены красным, под полем Email отображается сообщение «Ошибка».

        driver.find_element(
            By.XPATH, locators.button_login_and_registration).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.header_login)))
        driver.find_element(By.XPATH, locators.button_no_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.button_register)))
        driver.find_element(By.XPATH, locators.input_email).send_keys(
            existing_user['email'])
        driver.find_element(By.XPATH, locators.input_password).send_keys(
            existing_user['password'])
        driver.find_element(
            By.XPATH, locators.input_submit_password).send_keys(existing_user['password'])
        driver.find_element(
            By.XPATH, locators.button_create_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.text_under_field_email_mistake)))
        elements = driver.find_elements(
            By.CLASS_NAME, locators.class_name_error_fields)

        for n in elements:
            color = n.value_of_css_property('border')
            assert color == '1px solid rgb(255, 105, 114)'

        assert driver.find_element(
            By.XPATH, locators.text_under_field_email_mistake).text == 'Ошибка'
