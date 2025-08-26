"""
URL configuration for volunteerly project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from main import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home, name='home'),
    path('joinus', views.joinus, name='joinus'),
    path('saveenq/' , views.saveenq, name='saveenq'),
    path('login/', views.login, name='login'),
    path('NGO_listings/', views.trying, name='ngo'),
    path('opportunities/', views.opportunities, name='opp'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('donate/', views.don, name='don'),
    path('csr/', views.csr, name='csr'),
    path('blog/', views.blog, name='blog'),
    path('forum/', views.forum, name='forum'),
    path('ss/', views.sst, name='ss'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout, name='logout')

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
