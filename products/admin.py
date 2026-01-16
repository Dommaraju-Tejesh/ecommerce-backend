from django.contrib import admin
from .models import Product, Review


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'price',
        'brand',
        'category',
        'count_in_stock',
        'rating',
        'created_at',
    )
    list_filter = ('brand', 'category')
    search_fields = ('name', 'brand', 'category')
    ordering = ('-created_at',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'user', 'rating', 'created_at')
    list_filter = ('rating',)
