from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='index'),
    path('blog',views.blog,name='blog'),
    path('blogDetails/<int:pk>',views.blogDetails,name='blogDetails'),
    path('about',views.about,name='about'),
    path('contact',views.contact,name='contact'),
    path('team',views.team,name='team'),
    path('createblog',views.create_blog,name='createblog'),
    path('profile',views.profile,name='profile'),
    path('logout',views.logout_view,name='logout'),
    path('editBlog/<int:pk>/', views.editBlog, name='editBlog'),
    path('deleteBlog/<int:pk>/', views.delete_blog, name='deleteBlog'),



]
