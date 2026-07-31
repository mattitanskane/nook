from django.db import models
from django.contrib.auth.models import User

class Character(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField("character name", max_length=64)
    symbol = models.CharField("ASCII representation of character", max_length=1)
    colour = models.CharField("color of ASCII symbol", max_length=32)
    favourite_thing = models.CharField(max_length=64)

    # CHAT BASED GAME WITH /COMMANDS
    # graphical representation (?)
    # credits / gold / money / buttons / currency
    # current_task (if work buddy app)
    # attributes
    # abilities
    # stamina
    # health
    # inventory (user generated nonsense items / random drops)
    # home location
    # affliation
    # favourite_food
    # favourite_location
    # favourite_person
    # status message
    # thinking about (another user)
    # position (x, y)
    # location (name of area)
    # relationship with another user +-100
    # is_afk
    # is_asleep
    # is_drunk
    # is_hungry
    # is_thirsty
    # is_bloated
    # is_overwhelmed
    # is_comfortable
    # is_confused
    # is_mad
    

    def __str__(self):
        return f'{self.name}, {self.symbol}, {self.colour}'