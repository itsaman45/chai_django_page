from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request,'index.html')

def about(request):
    return HttpResponse("Hello World !! This is the About Page")

def contact(request):
    return HttpResponse("Hello Guys !! This is the Contact Page")