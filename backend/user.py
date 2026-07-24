class User:

    def __init__(self, name, last_login):
        self.name = name
        self.last_login = last_login

    def __str__(self):
        return f'{self.name} last login on {self.last_login}'