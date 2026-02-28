from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Adv
from django.db.models.functions import Lower
from django.db.models import Q
import random


def random_advs(count=4):
    all_advs = list(Adv.objects.all())
    if len(all_advs) <= count:
        return all_advs
    return random.sample(all_advs, count)


def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    all_posts = list(Post.objects.all())
    random_posts = random.sample(all_posts, min(6, len(all_posts)))
    advs = random_advs(4)
    context = {
        'hot_posts': hot_posts,
        'random_posts': random_posts,
        'advs': advs,
    }
    return render(request, "index.html", context)


def all_news_page(request):
    posts = Post.objects.all().order_by('-created_at')
    advs = random_advs(4)
    context = {
        'posts': posts,
        'advs': advs,
    }
    return render(request, "all-news.html", context)


def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    advs = random_advs(4)
    context = {
        'category': category,
        'posts': posts,
        'advs': advs,
    }
    return render(request, "news-by-category.html", context)


def search_page(request):
    advs = random_advs(4)
    context = {
        'advs': advs,
    }
    return render(request, "search.html", context)


def search_results(request):
    query = request.GET.get('q', '').strip()
    results = []

    if query:
        query_cf = query.casefold()
        all_posts = Post.objects.all()

        results = [
            post for post in all_posts
            if query_cf in post.title.casefold()
            or query_cf in post.content.casefold()
        ]

    advs = random_advs(4)

    context = {
        'query': query,
        'results': results,
        'advs': advs,
    }
    return render(request, "search-results.html", context)

def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)
    related_qs = list(Post.objects.filter(category=post.category).exclude(pk=pk))
    if len(related_qs) >= 4:
        related_posts = random.sample(related_qs, 4)
    else:
        others = list(Post.objects.exclude(pk=pk).exclude(pk__in=[p.pk for p in related_qs]))
        related_posts = related_qs + random.sample(others, min(4 - len(related_qs), len(others)))
    advs = random_advs(4)
    context = {
        'post': post,
        'related_posts': related_posts,
        'advs': advs,
    }
    return render(request, "read-news.html", context)
