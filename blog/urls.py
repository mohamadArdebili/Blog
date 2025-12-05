from django.urls import path
from . import views

app_name = "blog"
urlpatterns = [
    path("detail/<int:pk>", views.article_detail, name="article_detail"),
    # path("detail/<int:pk>", views.ArticleDetailView.as_view(), name="article_detail"),
    path("list/", views.ArticleListView.as_view(), name="article_list"),
    path("category/<int:pk>", views.category_detail, name="category_detail"),
    path("search", views.search_article, name="search_articles"),
    path("contact-us", views.ContactUsView.as_view(), name="contact_us"),
]
