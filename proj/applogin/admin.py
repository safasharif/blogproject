from django.contrib import admin
from .models import Login

@admin.register(Login)
class LoginAdmin(admin.ModelAdmin):
    list_display = ('username', 'role')
    list_filter = ('role',)
    search_fields = ('username',)
