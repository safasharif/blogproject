from django.contrib import admin
from .models import AppUser, Blog, Comment


@admin.register(AppUser)
class AppUserAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'login', 'created_at')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('created_at',)


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'content')
    list_filter = ('created_at',)
    date_hierarchy = 'created_at'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'blog', 'created_at')
    search_fields = ('text',)
    list_filter = ('created_at',)
