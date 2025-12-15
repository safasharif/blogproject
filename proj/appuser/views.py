from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Blog
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.core.paginator import Paginator


# Create your views here.
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render
from .models import Blog

from django.shortcuts import render
from django.db.models import Q
from django.core.paginator import Paginator
from appuser.models import Blog, AppUser
def index(request):
    query = request.GET.get('q')

    # 🔹 Logged-in user (navbar)
    appuser = None
    if request.session.get('login_id'):
        try:
            appuser = AppUser.objects.get(login_id=request.session['login_id'])
        except AppUser.DoesNotExist:
            pass

    # 🔹 Blog list
    blog_list = Blog.objects.all().order_by('-created_at')

    # 🔹 Search
    if query:
        blog_list = blog_list.filter(
            Q(content__icontains=query) |
            Q(author__username__icontains=query) |
            Q(author__appuser__first_name__icontains=query) |
            Q(author__appuser__last_name__icontains=query)
        )

    # 🔹 Pagination
    paginator = Paginator(blog_list, 6)
    page_number = request.GET.get('page')
    blogs = paginator.get_page(page_number)

    return render(request, 'user/index.html', {
        'blogs': blogs,
        'query': query,
        'appuser': appuser,
    })

def blog(request):
    blogs=Blog.objects.all()

    return render(request,'user/blog.html',{'blogs':blogs})

from .models import Blog, Comment

def blogDetails(request, pk):
    blog = Blog.objects.get(id=pk)
    comments = blog.comments.all()  # uses related_name

    if request.method == "POST":
        if request.user.is_authenticated:
            Comment.objects.create(
                blog=blog,
                user=request.user,
                text=request.POST.get('comment')
            )
            return redirect('blogDetails', pk=pk)
        else:
            return redirect('login')

    return render(request, 'user/blog-post.html', {
        'blog': blog,
        'comments': comments
    })

def about(request):
    return render(request,'user/about.html')

def contact(request):
    return render(request,'user/contact.html')


def team(request):
    return render(request,'user/team.html')



def create_blog(request):
    # 🔐 Check login via session
    login_id = request.session.get('login_id')
    if not login_id:
        return redirect('login')

    login_obj = get_object_or_404(Login, id=login_id)

    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')

        Blog.objects.create(
            author=login_obj,   # ✅ Login instance
            title=title,
            content=content,
            image=image
        )

        messages.success(request, "Blog posted successfully")
        return redirect('index')

    return render(request, 'user/create_blog.html')

# def profile(request):
#     return render(request,'user/profile.html')

# @login_required
# def profile(request):
#     profile = Profile.objects.get(user=request.user)

#     if request.method == 'POST':
#         new_username = request.POST.get('username')
#         new_email = request.POST.get('email')

#         # Username uniqueness
#         if User.objects.exclude(id=request.user.id).filter(username=new_username).exists():
#             messages.error(request, 'Username already taken')
#             return redirect('profile')

#         # Email uniqueness
#         if User.objects.exclude(id=request.user.id).filter(email=new_email).exists():
#             messages.error(request, 'Email already exists')
#             return redirect('profile')

#         # Update user fields
#         request.user.username = new_username
#         request.user.first_name = request.POST.get('first_name')
#         request.user.last_name = request.POST.get('last_name')
#         request.user.email = new_email

#         # Update profile image
#         if request.FILES.get('image'):
#             profile.image = request.FILES.get('image')

#         # Password change (no current password)
#         new_password = request.POST.get('new_password')
#         confirm_password = request.POST.get('confirm_password')

#         if new_password or confirm_password:
#             if new_password != confirm_password:
#                 messages.error(request, 'Passwords do not match')
#                 return redirect('profile')

#             request.user.set_password(new_password)
#             request.user.save()

#             # 🔹 Keep user logged in
#             login(request, request.user)

#             messages.success(request, 'Profile and password updated successfully')
#             return redirect('index')

#         request.user.save()
#         profile.save()

#         messages.success(request, 'Profile updated successfully')
#         return redirect('index')

#     return render(request, 'user/profile.html', {'profile': profile})
from django.contrib.auth.hashers import make_password
from .models import Login

from django.shortcuts import render, redirect, get_object_or_404
from applogin.models import Login
from .models import AppUser
from django.contrib import messages
import hashlib

def profile(request):
    # 🔐 Session check
    login_id = request.session.get('login_id')
    if not login_id:
        return redirect('login')

    # 🔹 Fetch logged-in user
    login_obj = get_object_or_404(Login, id=login_id)
    appuser = get_object_or_404(AppUser, login=login_obj)

    if request.method == 'POST':

        # ✅ SAFE field updates (no NULL errors)
        appuser.first_name = request.POST.get('first_name', appuser.first_name)
        appuser.last_name  = request.POST.get('last_name', appuser.last_name)
        appuser.email      = request.POST.get('email', appuser.email)

        # ✅ Profile image
        if request.FILES.get('image'):
            appuser.image = request.FILES['image']

        # 🔐 Password update
        new_password     = request.POST.get('password')
        confirm_password = request.POST.get('password1')

        if new_password:
            if new_password != confirm_password:
                messages.error(request, "Passwords do not match")
                return redirect('profile')

            # 🔒 Hash password
            login_obj.password = hashlib.sha256(
                new_password.encode()
            ).hexdigest()
            login_obj.save()

        # 💾 Save profile
        appuser.save()

        messages.success(request, "Profile updated successfully")
        return redirect('index')

    return render(request, 'user/profile.html', {
        'appuser': appuser
    })
def logout_view(request):
    logout(request)
    return redirect('login')   # or 'index'


def editBlog(request, pk):
    login_id = request.session.get('login_id')
    if not login_id:
        return redirect('login')

    blog = get_object_or_404(Blog, id=pk)

    # 🔒 Only author can edit
    if blog.author.id != login_id:
        return redirect('index')

    if request.method == 'POST':
        blog.title = request.POST.get('title')
        blog.content = request.POST.get('content')

        if request.FILES.get('image'):
            blog.image = request.FILES.get('image')

        blog.save()
        return redirect('blogDetails', pk=blog.id)

    return render(request, 'user/edit_blog.html', {'blog': blog})


def delete_blog(request, pk):
    login_id = request.session.get('login_id')
    if not login_id:
        return redirect('login')

    blog = get_object_or_404(Blog, id=pk)

    # 🔒 Only author can delete
    if blog.author.id != login_id:
        return redirect('index')

    if request.method == 'POST':
        blog.delete()
        return redirect('index')

    return redirect('blogDetails', pk=blog.id)