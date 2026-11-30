from django.shortcuts import render, redirect
# from .forms import RestaurantForm
from core.models import Restaurant, Sale, Rating, StaffRestaurant
from django.db.models import Sum,Prefetch
from django.utils import timezone
from core.forms import ProductOrderForm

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
            order = form.save()

            

            order.product.number_in_stock -= order.number_of_items
            order.product.save()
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