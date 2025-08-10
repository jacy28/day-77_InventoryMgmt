from django.contrib import admin
from .models import Product

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display=('id', 'name', 'price', 'in_stock')
    list_editable=('name', 'price', 'in_stock')
    search_fields=('name', 'price')
    list_filter=('price',)

admin.site.register(Product, ProductAdmin)