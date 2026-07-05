from django.shortcuts import render
from django.http import JsonResponse


def health(request):
    return JsonResponse({"status": "ok"})


def home(request):
    return render(request, "tutoring/home.html")

def about(request):
    return render(request, "tutoring/about.html")

def subjects(request):
    return render(request, "tutoring/subjects.html")

def contact(request):
    return render(request, "tutoring/contact.html")
