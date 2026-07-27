from django.contrib import admin

from .models import User
from .models import Character

admin.site.register(User)
admin.site.register(Character)
