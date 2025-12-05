from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.views.generic import ListView, DetailView, FormView, ArchiveIndexView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Article, Category, Comment, Message
from .forms import ContactUsForm, MessageForm


def article_detail(request, pk):
    article = get_object_or_404(Article, id=pk)
    if request.method == "POST":
        body = request.POST.get("body")
        parent_id = request.POST.get("parent_id")
        Comment.objects.create(article=article, author=request.user, body=body, parent_id=parent_id)

    # article = Article.objects.get(id=pk)
    return render(request, "blog/article_detail.html", context={"article": article})


def article_list(request):
    articles = Article.objects.all()
    page_number = request.GET.get("page")
    paginator = Paginator(articles, 2)
    objects_list = paginator.get_page(page_number)
    return render(request, "blog/article_list.html", context={
        "articles": objects_list,
        "active_page": "articles_list",
        # sending the string that must be displayed as the title of the page
        "page_title": "Recent"
    })


def category_detail(request, pk):
    """
    returns the articles of a particular category
    """
    category = get_object_or_404(Category, id=pk)
    # get list of all the articles of the gotten category
    articles = category.articles.all()
    return render(request, "blog/article_list.html", context={
        "articles": articles,
        # sending the string that must be displayed as the title of the page
        "page_title": category.title
    })


def search_article(request):
    """
    returns articles of a search query with name of q
    """
    q = request.GET.get("q")
    articles = Article.objects.filter(title__icontains=q)
    page_number = request.GET.get("page")
    paginator = Paginator(articles, 2)
    objects_list = paginator.get_page(page_number)
    return render(request, "blog/article_list.html", context={
        "articles": objects_list,
        # sending the string that must be displayed as the title of the page
        "page_title": q
    })


def contact_us(request):
    if request.method == "POST":
        form = MessageForm(data=request.POST)
        if form.is_valid():
            title = form.cleaned_data["title"]
            text = form.cleaned_data["text"]
            email = form.cleaned_data["email"]
            Message.objects.create(title=title, text=text, email=email)
    else:
        form = MessageForm()

    return render(request, "blog/contact_us.html", context={
        "form": form,
    })


# class ArticleDetailView(LoginRequiredMixin, DetailView):
#     model = Article
#     context_object_name = "article"


class ArticleListView(ListView):
    model = Article
    context_object_name = "articles"
    paginate_by = 1

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["active_page"] = "articles_list"
        return context


class ContactUsView(FormView):
    template_name = "blog/contact_us.html"
    form_class = MessageForm
    success_url = reverse_lazy("home_app:home")

    def form_valid(self, form):
        form_data = form.cleaned_data
        Message.objects.create(**form_data)
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["active_page"] = "contact_us"
        return context

