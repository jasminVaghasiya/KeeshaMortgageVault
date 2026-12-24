from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='enquiries_home'),
]