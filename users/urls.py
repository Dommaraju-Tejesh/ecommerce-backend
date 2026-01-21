from django.urls import path
from .views import getUserProfile, registerUser

urlpatterns = [
    path('profile/', getUserProfile, name='user-profile'),
    path('register/', registerUser, name='user-register'),
]
