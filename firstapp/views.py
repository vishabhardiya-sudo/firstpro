from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def book(request):
    return render(request, 'book.html')


def menu(request):
    return render(request, 'menu.html')


def register(request):
    if request.method == "POST":
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        uname = request.POST.get('uname')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')

        if not all([fname, lname, email, uname, pass1, pass2]):
            messages.error(request, "All fields are required")
            return redirect('register')

        if pass1 != pass2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=uname).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        try:
            validate_password(pass1)
        except ValidationError as e:
            for error in e.messages:
                messages.error(request, error)
            return redirect('register')

        User.objects.create_user(
            username=uname,
            email=email,
            password=pass1,
            first_name=fname,
            last_name=lname
        )

        messages.success(request, "Registration successful! Please login.")
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        uname = request.POST.get('uname')
        pwd = request.POST.get('pwd')

        if not uname or not pwd:
            messages.error(request, "Username and password are required")
            return redirect('login')

        user = authenticate(request, username=uname, password=pwd)

        if user is not None:
            auth_login(request, user)
            messages.success(request, f"Welcome {user.username}!")
            return redirect('/')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'login.html')


def logout_view(request):
    auth_logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('/')

from .models import MenuItem
from django.shortcuts import render

def menu(request):
    items = MenuItem.objects.filter(is_available=True)
    return render(request, 'menu.html', {'items': items})
