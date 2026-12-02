
class LoginSteps:
    def __init__(self, form):
        self.form = form

    def sign_in(self, username, password):
        self.form.open()
        self.form.enter_username(username)
        self.form.enter_password(password)
        self.form.tap_login()
