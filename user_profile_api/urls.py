from django.urls import path
from django.shortcuts import render
from django.urls import path, include 

def home(request): return render(request, "index.html")
def register_page(request): return render(request, "register.html")
def login_page(request): return render(request, "login.html")
def profile_page(request): return render(request, "profile.html")
def profile_edit_page(request): return render(request, "profile_edit.html")
def delete_page(request): return render(request, "confirm_delete.html")

urlpatterns = [
    path("", home, name="home"),
    path("register/", register_page, name="register"),
    path("login/", login_page, name="login"),
    path("profile/", profile_page, name="profile"),
    path("profile/edit/", profile_edit_page, name="profile-edit"),
    path("profile/delete/", delete_page, name="profile-delete"),
    path("api/", include("profiles.urls")),  # your API endpoints
]
