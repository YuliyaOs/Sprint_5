from request import new_user, data
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import locators


class TestCreateAds:

    def test_create_ads_without_authorization(self, driver):

        # Создание объявления неавторизованным пользователем
        # Что нужно сделать:
        # Нажать кнопку «Разместить объявление».

        # Проверить: отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь».

        driver.find_element(By.XPATH, locators.button_place_ad).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.button_login)))

        assert driver.find_element(
            By.XPATH, locators.header_to_place_an_ad_log_in).text == 'Чтобы разместить объявление, авторизуйтесь'

    def test_create_ads(self, driver, data_for_ad):

        # Создание объявления авторизованным пользователем
        # Что нужно сделать:
        # Авторизоваться под заранее созданным пользователем.
        # Заполнить все поля формы: «Название», «Описание товара», «Стоимость» — стоимость должна быть указана в числовом формате.
        # Выбрать из Dropdown «Категорию» и «Город».
        # Выбрать RabioButton «Состояние товара».
        # Нажать кнопку «Опубликовать».
        # Перейти в профиль пользователя.

        # Проверить: в блоке «Мои объявления» отображается созданное объявление.

        driver.find_element(
            By.XPATH, locators.button_login_and_registration).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.header_login)))
        driver.find_element(By.XPATH, locators.input_email).send_keys(
            new_user.new_user_email())
        driver.find_element(By.XPATH, locators.input_password).send_keys(
            data.password)
        driver.find_element(By.XPATH, locators.button_login).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.button_log_out)))
        driver.find_element(By.XPATH, locators.button_place_ad).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.header_new_ad)))
        driver.find_element(
            By.XPATH, locators.ad_name).send_keys(data_for_ad['name'])
        driver.find_element(
            By.XPATH, locators.ad_description).send_keys(data_for_ad['description'])
        driver.find_element(
            By.XPATH, locators.ad_price).send_keys(data_for_ad['price'])
        driver.find_element(By.XPATH, locators.ad_condition).click()
        driver.find_element(By.XPATH, locators.ad_category).click()
        driver.find_element(By.XPATH, locators.ad_category_books).click()
        driver.find_element(By.XPATH, locators.ad_city).click()
        driver.find_element(By.XPATH, locators.ad_city_ekaterinburg).click()
        driver.find_element(By.XPATH, locators.button_post).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.input_i_want_buy)))
        driver.find_element(By.XPATH, locators.user_avatar).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(
            (By.XPATH, locators.my_ads)))

        assert driver.find_element(By.XPATH, locators.my_ads) != None

        assert driver.find_element(
            By.XPATH, locators.my_ad_attr_with_name).text == data_for_ad['name']
