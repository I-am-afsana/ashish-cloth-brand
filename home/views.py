
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Cart, Wishlist, Order


def home(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'products': products})


def about(request):
    return render(request, 'about.html')


def shop(request):
    products = Product.objects.all()
    category = request.GET.get('category')

    if category:
        products = products.filter(category=category)

    return render(request, 'shop.html', {'products': products})


@login_required
def add_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        size = request.POST.get('size', 'M')
        quantity = int(request.POST.get('quantity', 1))

        if size not in product.sizes.split(','):
            messages.error(request, 'Please select a valid size.')
            return redirect('shop')

        if quantity < 1 or quantity > product.stock:
            messages.error(request, 'Invalid quantity.')
            return redirect('shop')

        item, created = Cart.objects.get_or_create(
            user=request.user,
            product=product,
            size=size,
            defaults={'quantity': quantity}
        )

        if not created:
            item.quantity += quantity
            item.save()

    return redirect('cart')


@login_required
def cart(request):
    items = Cart.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in items)
    return render(request, 'cart.html', {'items': items, 'total': total})


@login_required
def remove_cart(request, item_id):
    Cart.objects.filter(id=item_id, user=request.user).delete()
    return redirect('cart')


@login_required
def wishlist(request):
    items = Wishlist.objects.filter(user=request.user)
    return render(request, 'wishlist.html', {'items': items})


@login_required
def add_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Wishlist.objects.get_or_create(user=request.user, product=product)
    return redirect('wishlist')


@login_required
def remove_wishlist(request, item_id):
    Wishlist.objects.filter(id=item_id, user=request.user).delete()
    return redirect('wishlist')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def registration(request):
    if request.method == 'POST':
        from django.contrib.auth.models import User
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            login(request, user)
            return redirect('home')

    return render(request, 'registration.html')


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def checkout(request):
    items = Cart.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in items)

    if not items.exists():
        return redirect('cart')

    if request.method == 'POST':
        address = request.POST.get('address', '').strip()

        if address:
            Order.objects.create(
                user=request.user,
                total_amount=total,
                address=address
            )
            items.delete()
            messages.success(request, 'Your order has been placed!')
            return redirect('home')

    return render(request, 'checkout.html', {
        'items': items,
        'total': total
    })
