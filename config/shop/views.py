from django.shortcuts import render
from .models import Product, Order

# Create your views here.
def catalog(request):
    products = Product.objects.all()
    return render(request,'catalog.html', {"products": products})

def order_create(request):
    return render(request,'order_create.html')

def orders(request):
    orders = Order.objects.all()
    return render(request,'orders.html', {"orders": orders})

def product_detail(request):
    return render(request,'product_detail.html')

def profile(request):
    return render(request,'profile.html')