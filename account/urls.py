from django.urls import path
from .views import *

urlpatterns = [
    path('reg/',register,name='register'),
    path('',login_user,name='login'),
    path('logout/',logout_user,name='logout'),
    path('profile/',profile,name='profile'),
]