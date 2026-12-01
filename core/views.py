from django.shortcuts import render, redirect
# from .forms import RestaurantForm
from core.models import Restaurant, Sale, Rating, StaffRestaurant, Product
from django.db.models import Sum,Prefetch
from django.utils import timezone
from django.db import transaction
from core.forms import ProductOrderForm
from functools import partial

def email_user(email):
    print(f'Dear {email}, Thank you for your order')

def index(request):
    jobs = StaffRestaurant.objects.prefetch_related('restaurant' ,'staff')

    for job in jobs:
        print(job.restaurant.name)
        print(job.staff.name)
    return render(request, 'index.html')

def order_product(request):
    if request.POST:
        form = ProductOrderForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                product = Product.objects.select_for_update().get(
                    id = form.cleaned_data['product'].pk
                    
                )
                import time
                time.sleep(5)

                order = form.save()
                order.product.number_in_stock -= order.number_of_items
                order.product.save()
            transaction.on_commit(partial(email_user, "manasigharat@gmail.com"))
            return redirect('order-product')
        else:
            context = {'form':form}
            return render(request, 'order.html',context)

    form = ProductOrderForm()
    context = {'form': form}
    return render(request, 'order.html',context)

"""
    ratings = Rating.objects.only('rating','restaurant__name').select_related('restaurant')
    context = {'ratings' : ratings}

    restaurants = Restaurant.objects.filter(name__istartswith = 'c').prefetch_related('ratings','sales')
    context = {'restaurants' : restaurants}
"""