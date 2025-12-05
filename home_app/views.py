from django.shortcuts import render, redirect
from blog.models import Article
from django.urls import reverse


def home(request):
    articles = Article.objects.all()
    recent_articles = Article.objects.all()[:3]
    return render(request, template_name="home_app/index.html", context={
        "articles": articles,
        # "recent_articles": recent_articles,
        'active_page': 'home',
    })
