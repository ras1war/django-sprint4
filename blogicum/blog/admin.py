from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

from .models import Category, Comment, Location, Post

User = get_user_model()

admin.site.unregister(User)


@admin.register(User)
class BlogUserAdmin(UserAdmin):
    list_display = (*UserAdmin.list_display, 'posts_count')

    @admin.display(description='Кол-во постов')
    def posts_count(self, user):
        return user.posts.count()


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'created_at')
    list_editable = ('is_published',)
    list_filter = ('is_published',)
    search_fields = ('title', 'description')


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published', 'created_at')
    list_editable = ('is_published',)
    list_filter = ('is_published',)
    search_fields = ('name',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'author', 'category', 'location', 'pub_date', 'is_published'
    )
    list_editable = ('is_published',)
    list_filter = ('is_published', 'category', 'location')
    list_select_related = ('author', 'category', 'location')
    search_fields = ('title', 'text')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('text', 'post', 'author', 'created_at')
    list_select_related = ('post', 'author')
    search_fields = ('text',)
