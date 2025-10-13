from django.shortcuts import render


def home(request):
    return render(request, template_name="home_app/index.html", context={})
