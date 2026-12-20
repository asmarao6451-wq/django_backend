from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
def courses(request):
    return render(request, 'courses.html')

def courses(request):

    courses = [
        {"name": "Python Basics", "weeks": 4, "fee": 5000},
        {"name": "Django Web Development", "weeks": 8, "fee": 0},
        {"name": "React Frontend", "weeks": 6, "fee": 7500},
    ]

    context = {
        'city': 'bahawalpur',
        'courses': courses
    }

    return render(request, 'courses.html', context)