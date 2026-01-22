from django.urls import path
from .views import getUserProfile, register_user

urlpatterns = [
    path('register/', register_user, name='register'),
    path('profile/', getUserProfile, name='user-profile'),
]
