from django.contrib import admin
from django.urls import path, include
from static_pages_templates import views  

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', views.home, name='home'), 
    
    path('', include('accounts.urls')), 
    
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
]