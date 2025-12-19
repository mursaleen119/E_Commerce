from django.urls import path
from . import views
from .admin_views import AdminLoginView, admin_dashboard
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('admin/login/', AdminLoginView.as_view(), name='admin-login'),
    path('admin/dashboard/', admin_dashboard, name='admin-dashboard'),
]