from django.urls import path
from .views import text_to_voice_view, voice_to_voice_view

urlpatterns = [
    path('text-to-voice/', text_to_voice_view, name='text_to_voice'),
    path('voice-to-voice/', voice_to_voice_view, name='voice_to_voice'),
]
