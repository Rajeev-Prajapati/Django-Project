from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home(request):

    people = [
        {'name' : 'Priya', 'age' : 26},
        {'name' : 'Rajeev', 'age' : 30},
        {'name' : 'Golu', 'age' : 15},
        {'name' : 'Hello', 'age' : 54},
        {'name' : 'Varsha', 'age' : 17}
    ]
    return render(request, "home/index.html", context = {'page': "Django Tutorial 2026" ,'people' : people})

def success_page(request):
    return HttpResponse("<h1>Hey, This is success page.</h1>")

def about(request):
    context = {'page' : "About"}
    return render(request, "home/about.html", context)

def contact(request):
    context = {'page' : "Contact"}
    return render(request, "home/contact.html", context)