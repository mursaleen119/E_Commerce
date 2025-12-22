from django.contrib import admin
from .models import product

# Register your models here


@admin.register(product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock')
    search_fields = ('name',)
    list_filter = ('price', 'stock')







