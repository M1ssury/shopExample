from django.contrib import admin
from .models import Product, Order

# Register your models here.
@admin.register(Product)
class ProdictAdmin(admin.ModelAdmin):
    list_display = ('name',
                    'image',
                    'desc',
                    'price',
                    'discount',
                    'rating',
                    'stock',
                    'is_available'
                    )

@admin.register(Order)  
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "product", "delivery_address", "date"
    )
