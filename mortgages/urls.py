from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='mortgages_home'),
    path('calculator/', views.calculator, name='mortgage_calculator'),
]