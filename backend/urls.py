from django.urls import path
from . import views
from .admin_views import AdminLoginView, admin_dashboard
from django.contrib.auth import views as auth_views
from .views import(
    productlistview,
    addtocartview,
    cartview,
    updatecartview,
    deletecartitemview,
    createorderview,
    
    
)

urlpatterns = [
    path('', views.home_with_products, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('admin/login/', AdminLoginView.as_view(), name='admin-login'),
    path('admin/dashboard/', admin_dashboard, name='admin-dashboard'),
    path ('products/', productlistview.as_view(), name='product-list'),
    path('add-to-cart/', addtocartview.as_view(), name='add-to-cart'),
    path('cart/', cartview.as_view(), name='view-cart'),        
    path('update-cart/', updatecartview.as_view(), name='update-cart'),
    path('delete-cart-item/', deletecartitemview.as_view(), name='delete-cart-item'),
    path('create-order/', createorderview.as_view(), name='create-order'),  
    path('my-orders/', views.user_orders_view, name='user-orders'),
    
]