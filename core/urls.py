from django.contrib import admin
from django.urls import path, include
from api import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),  # your existing API routes

    # Frontend pages
    path('', views.home, name='home'),
    path('register/', views.register_page, name='register_page'),
    path('expenses/', views.expenses_page, name='expenses_page'),
]
