

from request import sender_stand_requests, data


def new_user_email():

    new_user = sender_stand_requests.sign_up_post(data.body)
    if new_user.status_code == 201:
        email = new_user.json()['user']['email']
        return email
