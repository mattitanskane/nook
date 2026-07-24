from django.db import models


class User(models.Model):
    name = models.CharField("username", max_length=64)
    last_login = models.DateTimeField(null=True)

    def __str__(self):
        return self.name



class Character(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField("character name", max_length=64)
    symbol = models.CharField("ASCII representation of character", max_length=1)
    colour = models.CharField("color of ASCII symbol", max_length=32)
    favourite_thing = models.CharField(max_length=64)

    def __str__(self):
        return f'{self.name}, {self.symbol}, {self.colour}'