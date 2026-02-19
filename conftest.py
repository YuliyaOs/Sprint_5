from selenium import webdriver
import pytest
import faker
import random
import test_data


url = "https://qa-desk.stand.praktikum-services.ru/"


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(url)
    yield driver
    driver.quit()


@pytest.fixture
def email():
    email = faker.Faker().email(False, test_data.email_domain)
    return email


@pytest.fixture
def password():
    password = random.randint(100000, 9999999)
    return password


@pytest.fixture
def existing_user():
    email = test_data.email_user
    password = test_data.password_user
    return {'email': email, 'password': password}


@pytest.fixture
def data_for_ad():
    name = test_data.ad_name
    description = test_data.ad_description
    price = test_data.ad_price
    return {'name': name, 'description': description, 'price': price}
