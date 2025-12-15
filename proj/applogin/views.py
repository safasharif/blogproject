
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Login
from appuser.models import AppUser
import hashlib


# Create your views here.


# def login(request):
#     if request.method == 'POST':
#         username = request.POST.get('username', '').strip()
#         password = request.POST.get('password', '').strip()

#         # 🔹 Empty field validation
#         if not username or not password:
#             messages.error(request, 'Username and password are required')
#             return redirect('login')

#         user = authenticate(username=username, password=password)

#         # 🔹 Invalid credentials
#         if user is None:
#             messages.error(request, 'Invalid username or password')
#             return redirect('login')

#         # 🔹 User inactive
#         if not user.is_active:
#             messages.error(request, 'Your account is disabled')
#             return redirect('login')

#         # 🔹 Login user
#         auth_login(request, user)

#         # 🔹 Role-based redirect (safe)
#         try:
#             if user.profile.role == 'admin':
#                 return redirect('allblogs')
#         except:
#             pass

#         return redirect('index')

#     return render(request, 'login/login.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        hashed = hashlib.sha256(password.encode()).hexdigest()

        user = Login.objects.filter(
            username=username,
            password=hashed
        ).first()

        # ❌ invalid credentials
        if not user:
            messages.error(request, 'Invalid credentials')
            return redirect('login')

        # ❌ blocked user
        if not user.is_active:
            messages.error(request, 'Your account is blocked by admin')
            return redirect('login')

        # ✅ login success
        request.session['login_id'] = user.id
        request.session['role'] = user.role

        if user.role == 'admin':
            return redirect('allblogs')

        return redirect('index')

    return render(request, 'login/login.html')


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm = request.POST['password1']
        first = request.POST['firstName']
        last = request.POST['lastName']
        email = request.POST['email']
        image = request.FILES.get('profile_image')

        if password != confirm:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if Login.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        hashed = hashlib.sha256(password.encode()).hexdigest()

        login_obj = Login.objects.create(
            username=username,
            password=hashed,
            role='user'
        )

        AppUser.objects.create(
            login=login_obj,
            first_name=first,
            last_name=last,
            email=email,
            image=image
        )

        messages.success(request, "Registration successful")
        return redirect('login')

    return render(request, 'login/register.html')


def forgot_password(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        new_password = request.POST.get('password')
        confirm_password = request.POST.get('password1')

        if not all([username, email, new_password, confirm_password]):
            messages.error(request, "All fields are required")
            return redirect('forgot_password')

        if new_password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('forgot_password')

        try:
            login_obj = Login.objects.get(username=username)
            user = AppUser.objects.get(login=login_obj, email=email)
        except (Login.DoesNotExist, AppUser.DoesNotExist):
            messages.error(request, "Invalid username or email")
            return redirect('forgot_password')

        hashed = hashlib.sha256(new_password.encode()).hexdigest()
        login_obj.password = hashed
        login_obj.save()

        messages.success(request, "Password reset successful. Please login.")
        return redirect('login')

    return render(request, 'login/forgot_password.html')
