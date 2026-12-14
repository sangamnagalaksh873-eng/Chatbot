from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .forms import RegisterForm, EmailLoginForm


# Create your views here.

def register_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your NEXORA AI account has been created!"
            )

            return redirect("login")

    else:
        form = RegisterForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )


def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = EmailLoginForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data["email"].strip()
            password = form.cleaned_data["password"]

            user = User.objects.filter(
                email__iexact=email
            ).first()

            if user:
                authenticated_user = authenticate(
                    request,
                    username=user.username,
                    password=password
                )

                if authenticated_user is not None:
                    login(request, authenticated_user)

                    return redirect("dashboard")

            messages.error(
                request,
                "Invalid email address or password."
            )

    else:
        form = EmailLoginForm()

    return render(
        request,
        "accounts/login.html",
        {"form": form}
    )


@login_required
def dashboard_view(request):

    return render(
        request,
        "dashboard.html"
    )


@login_required
def logout_view(request):

    if request.method == "POST":
        logout(request)
        return redirect("login")

    return redirect("dashboard")