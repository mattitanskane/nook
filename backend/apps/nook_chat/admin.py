from django.contrib import admin

from .models import Character
from .models import ChatSession
from .models import ChatMessage

admin.site.register(Character)
admin.site.register(ChatSession)
admin.site.register(ChatMessage)
