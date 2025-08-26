from django.shortcuts import render,redirect,HttpResponse
from .models import Registration 
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login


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
        request.session['user_first_name'] = nm
        request.session['user_logged_in'] = True
        context = {'user_first_name': nm}
        return render(request, "home.html", context)
    
    return render(request, "home.html")

def home(request):
    context = {}
    if request.session.get('user_logged_in'):
        context['user_first_name'] = request.session.get('user_first_name')
        context['user_email'] = request.session.get('user_email')
    return render(request, 'home.html', context)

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

def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = Registration.objects.get(email=email, password=password)
            request.session['user_first_name'] = user.first_name
            request.session['user_email'] = user.email
            request.session['user_logged_in'] = True
            return redirect('home')
        except Registration.DoesNotExist:
            return render(request, "login.html", {'error': 'Invalid email or password'})
    
    return render(request, "login.html")

def logout(request):
    request.session.flush()
    if request.user.is_authenticated:
        auth_logout(request)
    return redirect('home')

def profile(request):
    return render(request, 'profile.html')
