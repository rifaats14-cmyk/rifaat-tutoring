from django.urls import path
from . import views


urlpatterns = [
    path("healthz/", views.health, name="health"),
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("subjects/", views.subjects, name="subjects"),
    path("contact/", views.contact, name="contact"),
]
