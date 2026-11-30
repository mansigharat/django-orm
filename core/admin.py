from django.contrib import admin
from core.models import Restaurant, Sale, Rating, Product, Order

admin.site.register(Restaurant)
admin.site.register(Sale)
admin.site.register(Rating)
admin.site.register(Product)
admin.site.register(Order)

# username : orm
# password : 1234