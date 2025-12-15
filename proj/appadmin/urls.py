from django.urls import path
from . import views

urlpatterns = [
    path('adminindex',views.adminindex,name='adminindex'),
    path('bloglist',views.bloglist,name='bloglist'),
    path('viewBlog/<int:pk>',views.viewBlog,name='viewBlog'),
    path('delete/<int:blog_id>',views.admin_delete_blog,name='delete'),
    path('allblogs',views.allblogs,name='allblogs'),
    path('users',views.users_list,name='users'),
    path('block_user/<int:login_id>/', views.block_user, name='block_user'),
    path('unblock_user/<int:login_id>/', views.unblock_user, name='unblock_user'),
    path('delete_user/<int:login_id>/', views.delete_user, name='delete_user'),
        path('logout/', views.logout_view, name='logout'),


]