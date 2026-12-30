
from django.contrib import admin
from .models import Product, Cart, Wishlist, Order


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock')
    list_editable = ('price', 'stock')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    ordering = ('category', 'name')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'address')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'size', 'quantity')
    list_filter = ('size',)
    search_fields = ('user__username', 'product__name')
    list_select_related = ('user', 'product')


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'product')
    search_fields = ('user__username', 'product__name')
    list_select_related = ('user', 'product')


admin.site.site_header = 'Ashish Store Administration'
admin.site.site_title = 'Ashish Store Admin'
admin.site.index_title = 'Website management'
