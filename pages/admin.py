
from django.contrib import admin
from .models import Product, Order


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    list_filter = ('category',)
    search_fields = ('name',)


class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'phone', 'total_amount', 'status', 'order_date')
    list_filter = ('status', 'order_date')
    search_fields = ('full_name', 'email', 'phone')


admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
