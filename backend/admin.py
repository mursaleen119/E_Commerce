from django.contrib import admin
from .models import Product, Cart, CartItem, Order, OrderItem, Article

# Remove duplicate registration
admin.site.register(CartItem)
admin.site.register(OrderItem)
admin.site.register(Article)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock')
    search_fields = ('name',)
    list_filter = ('price', 'stock')

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user',)  # Removed 'quantity' as it is not valid
    search_fields = ('user__username',)
    list_filter = ('user',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_price', 'created_at')
    search_fields = ('user__username',)
    list_filter = ('created_at',)

