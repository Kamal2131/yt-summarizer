# api/urls.py
from django.urls import path
from .views import YouTubeChatBotAPIView

urlpatterns = [
    path("chat/", YouTubeChatBotAPIView.as_view(), name="youtube-chatbot"),
]
