from django.shortcuts import render

def home(request):
    return render(request, 'mortgages/home.html')


def calculator(request):
    return render(request, 'mortgages/calculator.html')