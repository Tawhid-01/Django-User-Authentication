from django.shortcuts import render,redirect
from myapp.models import *
from django.contrib import messages
from django.contrib.auth import authenticate,login

# Create your views here.

def registerPage(req):
    if req.method == 'POST':
        r_username = req.POST.get('username')
        r_email = req.POST.get('email')
        r_password = req.POST.get('password')
        r_cconfirm_password = req.POST.get('cconfirm_password')

        user_exists = UserModel.objects.filter(username=r_username).exists()
        email_exists = UserModel.objects.filter(email=r_email).exists()

        if user_exists or email_exists:
            messages.error(req, "Username or Email is already taken.")
        else:
           
            if r_password == r_cconfirm_password:
                UserModel.objects.create_user(
                    username=r_username,
                    email=r_email,
                    password=r_password
                )
                return redirect('login') 
            else:
              
                messages.error(req, "Passwords do not match.")

    
    return render(req, 'account/register.html')


def loginPage(req):

    if req.method == 'POST':
        l_username = req.POST.get('username')
        l_password = req.POST.get('password')

        user = authenticate(req, username=l_username, password=l_password)

        if user:
            login(req, user)
            return redirect('dashboard')

    return render(req, 'account/login.html')

def dashboardPage(req):
    return render(req, 'page/dashboard.html')