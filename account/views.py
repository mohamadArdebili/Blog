from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import LoginForm, UserEditForm


def login_user(request):
    if request.user.is_authenticated:
        return redirect("home_app:home")

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = User.objects.get(username=form.cleaned_data.get("username"))
            login(request, user)
            return redirect("home_app:home")
    else:
        form = LoginForm()
    return render(request, "account/login.html", context={"form": form})
    # username = request.POST.get('username')
    # password = request.POST.get('password')
    # user = authenticate(request, username=username, password=password)
    # if user is not None:
    #     login(request, user)
    #     return redirect("home_app:home")
    # return render(request, template_name="account/login.html", context={})


def register_user(request):
    context = {"errors": []}
    if request.user.is_authenticated:
        return redirect("home_app:home")

    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        if password1 != password2:
            context["errors"].append("passwords are not same")
            return render(request, template_name="account/register.html", context=context)

        user = User.objects.create(username=username, password=password1)
        login(request, user)
        return redirect("home_app:home")
    return render(request, template_name="account/register.html", context={})


def user_edit(request):
    user = request.user
    form = UserEditForm(instance=user)
    if request.method == "POST":
        form = UserEditForm(data=request.POST, instance=user)
        if form.is_valid():
            form.save()

    return render(request, "account/user_edit.html", context={"form": form})


def logout_user(request):
    logout(request)
    return redirect("home_app:home")
