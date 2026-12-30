from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home_page'),
    path('shop/', views.shop, name='shop'),
    path('frock/', views.frock, name='frock'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('collection/', views.collection, name='collection'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('track-order/', views.track_order, name='track_order'),
    path('login/', views.login, name='login'),
    path('update-cart/<int:product_id>/', views.update_cart, name='update_cart'),
    path('remove-from-cart/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('register/', views.register, name='register'),
    path('increase-cart/<int:product_id>/', views.increase_cart, name='increase_cart'),
    path('decrease-cart/<int:product_id>/', views.decrease_cart, name='decrease_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('my-orders/', views.my_orders, name='my_orders'),
    path('help/', views.help_page, name='help'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
]

