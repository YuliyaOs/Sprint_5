import requests
from request import configurations
from request import data


def sign_up_post(body):
    return requests.post(configurations.URL,
                         json=body,
                         headers=data.headers)
