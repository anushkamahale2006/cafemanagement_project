"""
URL configuration for cafemanagement_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from cafe import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.CafeListView.as_view(), name='cafe_list'),
    path('cafes/add/', views.CafeCreateView.as_view(), name='cafe_add'),
    path('cafes/<int:pk>/edit/', views.CafeUpdateView.as_view(), name='cafe_edit'),
    path('cafes/<int:pk>/delete/', views.CafeDeleteView.as_view(), name='cafe_delete'),
    path('cafes/<int:cafe_pk>/menu/add/', views.MenuItemCreateView.as_view(), name='menu_add'),
    path('menu/<int:pk>/edit/', views.MenuItemUpdateView.as_view(), name='menu_edit'),
    path('menu/<int:pk>/delete/', views.MenuItemDeleteView.as_view(), name='menu_delete'),
]
