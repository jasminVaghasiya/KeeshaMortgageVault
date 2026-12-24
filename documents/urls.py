from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='documents_home'),
]