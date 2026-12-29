from django.core.paginator import Paginator
from django.db.models import Count
from django.utils import timezone

from .models import Post

POSTS_PER_PAGE = 10


def get_posts(posts=Post.objects, only_published=True, count_comments=True):
    posts = posts.select_related('author', 'category', 'location')
    if only_published:
        posts = posts.filter(
            is_published=True,
            pub_date__lte=timezone.now(),
            category__is_published=True,
        )
    if count_comments:
        posts = posts.annotate(
            comment_count=Count('comments')
        ).order_by(*Post._meta.ordering)
    return posts


def get_page(request, posts, per_page=POSTS_PER_PAGE):
    return Paginator(posts, per_page).get_page(request.GET.get('page'))
