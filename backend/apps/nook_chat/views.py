from django.shortcuts import render

from nook_chat.models import ChatMessage


def index(request):
    chatmessages = ChatMessage.objects.select_related("sender", "session").all().order_by("timestamp")
    context = {"chatmessages": chatmessages}
    return render(request, "nook/index.html", context)