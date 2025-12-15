from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from appuser.models import Blog
from django.contrib.auth.models import User



from django.shortcuts import render, redirect


def adminindex(request):
    if not request.session.get('login_id'):
        return redirect('login')

    if request.session.get('role') != 'admin':
        return redirect('index')

    admin_user = Login.objects.get(id=request.session['login_id'])

    return render(request, 'admin/adminindex.html', {
        'admin_user': admin_user
    })


# 🔐 ADMIN BLOG LIST


def bloglist(request):
    blogs = Blog.objects.all()
    return render(request, 'admin/bloglist.html', {'blogs': blogs})



# 🔐 ADMIN VIEW SINGLE BLOG

def viewBlog(request, pk):
    blog = get_object_or_404(Blog, id=pk)
    return render(request, 'admin/viewblog.html', {'blog': blog})

# 🔐 ADMIN DELETE BLOG
def admin_delete_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)

    if request.method == 'POST':
        blog.delete()
        messages.success(request, 'Blog deleted successfully')

    return redirect('bloglist')    # correct after delete

def allblogs(request):
    blogs = Blog.objects.all()
    return render(request, 'admin/allblog.html', {'blogs': blogs})


from appuser.models import AppUser
from applogin.models import Login


from django.shortcuts import render, redirect
from applogin.models import Login
from appuser.models import AppUser

def users_list(request):
    # 🔐 Check login
    login_id = request.session.get('login_id')
    if not login_id:
        return redirect('login')

    # 🔐 Check admin role
    admin = Login.objects.get(id=login_id)
    if admin.role != 'admin':
        return redirect('index')

    # 👥 Fetch only normal users
    users = AppUser.objects.select_related('login').filter(login__role='user')

    return render(request, 'admin/users.html', {
        'users': users
    })
def block_user(request, login_id):
    admin_id = request.session.get('login_id')
    admin = Login.objects.get(id=admin_id)

    if admin.role != 'admin':
        return redirect('index')

    user = Login.objects.get(id=login_id)
    user.is_active = False
    user.save()

    return redirect('users')


def unblock_user(request, login_id):
    admin_id = request.session.get('login_id')
    admin = Login.objects.get(id=admin_id)

    if admin.role != 'admin':
        return redirect('index')

    user = Login.objects.get(id=login_id)
    user.is_active = True
    user.save()

    return redirect('users')


def delete_user(request, login_id):
    admin_id = request.session.get('login_id')
    admin = Login.objects.get(id=admin_id)

    if admin.role != 'admin':
        return redirect('index')

    login = Login.objects.get(id=login_id)
    AppUser.objects.filter(login=login).delete()
    login.delete()

    return redirect('users')

from django.contrib.auth import logout


def logout_view(request):
    logout(request)
    return redirect('login') 