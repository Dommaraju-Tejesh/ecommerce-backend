from django.contrib import admin
from .models import Order, OrderItem, ShippingAddress


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'total_price',
        'is_paid',
        'is_delivered',
        'created_at',
    )
    list_filter = ('is_paid', 'is_delivered')
    search_fields = ('id', 'user__username')
    ordering = ('-created_at',)


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('product', 'order', 'qty', 'price')


@admin.register(ShippingAddress)
class ShippingAddressAdmin(admin.ModelAdmin):
    list_display = ('order', 'city', 'country')
