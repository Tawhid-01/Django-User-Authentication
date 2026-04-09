from django.urls import path
from myapp.views import *

urlpatterns = [
    path('', registerPage, name='register'),
    path('login/', loginPage, name='login'),
    path('dashboard/', dashboardPage, name='dashboard'),
]
