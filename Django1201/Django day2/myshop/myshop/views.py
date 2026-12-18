
#Brain/logic of our website
from django.http import HttpResponse
from django.shortcuts import render
from .models import Product
def home(request):
    return HttpResponse("I am using your website!!")
def login(request):
    return render(request, "login.html")
def register(request):
    return render(request, "register.html")
