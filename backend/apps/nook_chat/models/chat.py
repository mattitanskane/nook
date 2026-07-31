from django.db import models
from django.contrib.auth.models import User

class ChatSession(models.Model):
    created_at = models.DateTimeField()

    def __str__(self):
        return f'{self.created_at}'
    
class ChatMessage(models.Model):
    content = models.CharField(max_length=120)
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    timestamp = models.DateTimeField()
    session = models.ForeignKey(ChatSession, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.sender}, {self.content}, {self.timestamp}'
