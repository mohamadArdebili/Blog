from django.shortcuts import render


def login(request):
    return render(request, template_name="account/login.html", context={})
