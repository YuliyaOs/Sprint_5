
ad_name = './/input[@name="name"]'
ad_description = './/textarea[@name="description"]'
ad_price = './/input[@name="price"]'
ad_condition = './/input[@type="radio" and @value="Б/У"]/following-sibling::div'
ad_category = './/input[@name="category"]/following-sibling::button'
ad_category_books = './/button[contains(@class,"dropDownMenu_btn")]/span[text()="Книги"]/parent::button'
ad_city = './/input[@name="city"]/following-sibling::button'
ad_city_ekaterinburg = './/button[contains(@class,"dropDownMenu_btn")]/span[text()="Екатеринбург"]/parent::button'

button_login_and_registration = './/button[text()="Вход и регистрация"]'
button_login = './/button[text()="Войти"]'
button_place_ad = './/button[text()="Разместить объявление"]'
button_no_account = ".//button[text()='Нет аккаунта']"
button_register = './/h1[text()="Зарегистрироваться"]'
button_create_account = './/button[text()="Создать аккаунт"]'
button_log_out = './/button[text()="Выйти"]'
button_post = './/button[text()="Опубликовать"]'
button_page = './/button[contains(@class,"arrowButton")][2]'

class_name_error_fields = 'input_inputError__fLUP9'

head_my_profile = './/h1[text()="Мой профиль"]'
header_login = './/h1[text()="Войти"]'
header_new_ad = './/h1[text()="Новое объявление"]'
header_to_place_an_ad_log_in = './/h1[text()="Чтобы разместить объявление, авторизуйтесь"]'

input_email = './/input[@name="email"]'
input_password = './/input[@name="password"]'
input_submit_password = './/input[@name="submitPassword"]'
input_i_want_buy = './/input[@placeholder="Я хочу купить..."]'

my_ads = './/div[@class="card"][last()]'
my_ad_attr_with_name = './/div[@class="card"][last()]/div/div[@class="about"]/h2'
my_ads_empty = './/h1[text()="Мои объявления"]/following-sibling::h2'

text_under_field_email = './/span[text()]'
text_under_field_email_mistake = './/span[text()="Ошибка"]'

user_name = './/h3[@class="profileText name"]'
user_avatar = './/button[@class="circleSmall"]'
