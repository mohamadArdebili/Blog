from blog.models import Article, Category


def recent_articles(request):
    """
    returns list of recent articles and categories,
    to be accessed in all templates as {{recent_articles}}
    through a loop
    """

    recent_articles = Article.objects.order_by("-created_at")
    categories = Category.objects.all()
    return {"recent_articles": recent_articles, "categories": categories}
