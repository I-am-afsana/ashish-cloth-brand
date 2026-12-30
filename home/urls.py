
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('shop/', views.shop, name='shop'),
    path('cart/', views.cart, name='cart'),
    path('add-cart/<int:product_id>/', views.add_cart, name='add_cart'),
    path('remove-cart/<int:item_id>/', views.remove_cart, name='remove_cart'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('add-wishlist/<int:product_id>/', views.add_wishlist, name='add_wishlist'),
    path('remove-wishlist/<int:item_id>/', views.remove_wishlist, name='remove_wishlist'),
    path('login/', views.login_view, name='login'),
    path('register/', views.registration, name='registration'),
    path('logout/', views.logout_view, name='logout'),
    path('checkout/', views.checkout, name='checkout'),
]
