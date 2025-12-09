"""
URL configuration for customerproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from customerapp import views   # 👈 put your app name here

urlpatterns = [
    path('', views.add_customer, name='home'),
    path('admin/', admin.site.urls),
    path('add/', views.add_customer, name='add_customer'),
    path('customers/', views.all_customers, name='all_customers'),
    path('filtered/', views.filtered_customers, name='filtered_customers'),
]
