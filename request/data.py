import faker
import test_data


email = faker.Faker().email(False, test_data.email_domain)
password = '12345'

headers = {
    "Content-Type": "application/json"
}

body = {'email': email,
        'password': password, 'submitPassword': password}
