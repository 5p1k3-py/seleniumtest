from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Columns shown in the list view
    list_display = ('product_code', 'full_name', 'brand', 'price_regular')
    # Fields that are searchable
    search_fields = ('product_code', 'full_name', 'brand')
    # Filter sidebar
    list_filter = ('brand', 'color')