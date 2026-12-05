from django.urls import path
from .views import *

urlpatterns = [
    path('', catalog, name='catalog'),
    path('orders/', orders, name='orders'),
    path('profile', orders, name='profile'),
    path('order_create/', order_create, name='orders_create'),
    path('product_detail/', product_detail, name='product_detail'),
]
