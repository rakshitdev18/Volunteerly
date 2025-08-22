from django.shortcuts import render,redirect
from .models import Registration
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html')

def joinus(request):
     return render(request, 'joinus.html')
 
def saveenq(request):
    if request.method == 'POST':
        ut= request.POST.get('user_type')
        nm= request.POST.get('first_name')
        lm= request.POST.get('last_name')
        em= request.POST.get('email')
        pw= request.POST.get('password')
        en= Registration(user_type=ut, first_name=nm, last_name=lm, email=em, password=pw)
        en.save()
    return render(request, "home.html")

def login(request):
    return render(request, "login.html")

def trying(request):
    return render(request, "ngo_listing.html")

def opportunities(request):
    return render(request, "opp.html")

def dashboard(request):
    return render(request, "dashboard.html")

def don(request):
    return render(request, "don.html")

def csr(request):
    return render(request, "csr.html")

def blog(request):
    return render(request, "vb.html")

def forum(request):
    return render(request, "forum.html")

def sst(request):
    return render(request, "ss.html")

def profile(request):
    return render(request, "profile.html")

@login_required
def logout(request):
    auth_logout(request)
    return redirect('home')