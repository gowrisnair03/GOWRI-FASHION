from django.shortcuts import render,redirect, get_object_or_404
from .models import Product
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from django.contrib import messages
from .forms import RegisterForm
from .models import Product
from .models import Product, Order
from django.contrib.auth.decorators import login_required


from django.contrib.auth import authenticate, login as auth_login
from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model

User = get_user_model()

def home(request):
    products = Product.objects.all()[:4]

    return render(request, 'home.html', {
        'products': products
    })

def shop(request):
    search_query = request.GET.get('search', '')
    selected_category = request.GET.get('category', '')

    products = Product.objects.all()

    if search_query:
        products = products.filter(name__icontains=search_query)

    if selected_category:
        products = products.filter(category=selected_category)

    categories = Product.CATEGORY_CHOICES

    return render(request, 'shop.html', {
        'products': products,
        'search_query': search_query,
        'categories': categories,
        'selected_category': selected_category,
    })

def frock(request):
    products = Product.objects.filter(category='frock')

    return render(request, 'frock.html', {
        'products': products
    })

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(request, 'product_detail.html', {
        'product': product
    })    

def contact(request):
    return render(request, 'contact.html')


def about(request):
    return render(request, 'about.html')


def collection(request):
    return render(request, 'collection.html')


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart

    return redirect('cart')


def cart(request):
    cart_data = request.session.get('cart', {})

    cart_items = []
    total = 0

    for product_id, quantity in cart_data.items():
        product = get_object_or_404(Product, id=product_id)

        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


def track_order(request):
    order = None
    error = None

    if request.method == 'POST':
        order_id = request.POST.get('order_id')

        try:
            order = Order.objects.get(id=order_id)
        except (Order.DoesNotExist, ValueError):
            error = "Order not found. Please check your Order ID."

    return render(request, 'track_order.html', {
        'order': order,
        'error': error,
    })


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = User.objects.get(email__iexact=email)
            authenticated_user = authenticate(
                request,
                username=user.username,
                password=password
            )

            if authenticated_user is not None:
                auth_login(request, authenticated_user)
                return redirect('home')

            messages.error(request, 'Incorrect password.')

        except User.DoesNotExist:
            messages.error(request, 'No account found with this email.')

    return render(request, 'login.html')
    
def update_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        quantity = int(request.POST.get('quantity', 1))

        if quantity > 0:
            cart[product_id] = quantity

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

def increase_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


def decrease_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart and cart[product_id] > 1:
        cart[product_id] -= 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')    


def checkout(request):
    cart_data = request.session.get('cart', {})

    if not cart_data:
        messages.error(request, "Your cart is empty.")
        return redirect('cart')

    cart_items = []
    total = 0

    for product_id, quantity in cart_data.items():
        product = get_object_or_404(Product, id=product_id)
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal,
        })

    if request.method == 'POST':
        Order.objects.create(
            customer=request.user if request.user.is_authenticated else None,
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            pincode=request.POST.get('pincode'),
            total_amount=total
        )

        request.session['cart'] = {}
        request.session.modified = True

        messages.success(request, "Your order has been placed successfully!")
        return redirect('home')

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total,
    })

@login_required
def my_orders(request):
    orders = Order.objects.filter(
        customer=request.user
    ).order_by('-id')

    return render(request, 'my_orders.html', {
        'orders': orders
    })

def help_page(request):
    return render(request, 'help.html')    
