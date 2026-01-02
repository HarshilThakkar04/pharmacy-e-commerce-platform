from django.shortcuts import render, get_object_or_404, redirect
from .models import ContactInfo, MenuItem, MenuSection, MenuLink, Hero, Feature, Advertisement, Category, Advertisement2, Brand, Product, User, PaymentMethod
from django.db.models import Q
from django.http import JsonResponse, HttpResponse
import json
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from PIL import Image, ImageDraw
import io

def home(request):
    # Get active contact info
    contact_info = ContactInfo.objects.filter(is_active=True).first()
    
    # Get active menu items and their related sections and links
    menu_items = MenuItem.objects.filter(is_active=True)
    sections = MenuSection.objects.filter(is_active=True)
    links = MenuLink.objects.filter(is_active=True)
    
    # Get active hero content
    hero = Hero.objects.filter(is_active=True).first()
    
    # Get active features
    features = Feature.objects.filter(is_active=True)
    
    # Get all active advertisements
    side_ads = Advertisement.objects.filter(is_active=True).order_by('order')  # Get all active advertisements ordered by order field
    
    # Get all active advertisements for section 2
    side_ads2 = Advertisement2.objects.filter(is_active=True).order_by('order')
    
    # Get active categories
    categories = Category.objects.filter(is_active=True).order_by('order')
    
    # Get active brands
    brands = Brand.objects.filter(is_active=True).order_by('order')
    
    # Get popular products
    popular_products = Product.objects.filter(is_popular=True)[:4]
    
    context = {
        'contact_info': contact_info,
        'menu_items': menu_items,
        'sections': sections,
        'links': links,
        'hero': hero,
        'features': features,
        'side_ads': side_ads,
        'side_ads2': side_ads2,
        'categories': categories,
        'brands': brands,
        'popular_products': popular_products,
    }
    
    return render(request, 'pharmacy_site/home.html', context)

def product_list(request):
    # Get all products
    products = Product.objects.all()
    popular_products = Product.objects.filter(is_popular=True)
    
    # Get search query
    search_query = request.GET.get('q', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(brand__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Get filter parameters
    category = request.GET.get('category')
    brand = request.GET.get('brand')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    # Apply filters
    if category:
        products = products.filter(category=category)
    if brand:
        products = products.filter(brand=brand)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    
    # Get distinct categories and brands for filters
    categories = Product.objects.values_list('category', flat=True).distinct()
    brands = Product.objects.values_list('brand', flat=True).distinct()
    
    # Get context variables for base template
    contact_info = ContactInfo.objects.first()
    menu_items = MenuItem.objects.all()
    sections = MenuSection.objects.all()
    links = MenuLink.objects.all()
    
    context = {
        'products': products,
        'popular_products': popular_products,
        'categories': categories,
        'brands': brands,
        'search_query': search_query,
        # Base template context
        'contact_info': contact_info,
        'menu_items': menu_items,
        'sections': sections,
        'links': links,
    }
    
    return render(request, 'pharmacy_site/product_list.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    related_products = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'pharmacy_site/product_detail.html', context)

def search_api(request):
    query = request.GET.get('q', '')
    if not query:
        return JsonResponse({'suggestions': []})
    
    # Search in product names and brands
    products = Product.objects.filter(
        Q(name__icontains=query) | 
        Q(brand__icontains=query)
    )[:5]  # Limit to 5 suggestions
    
    suggestions = [
        {
            'name': product.name,
            'brand': product.brand,
            'url': f'/products/{product.id}/'
        }
        for product in products
    ]
    
    return JsonResponse({'suggestions': suggestions})

def wishlist(request):
    # Get wishlist items from localStorage (passed via template)
    wishlist_items = []
    if request.method == 'POST':
        try:
            wishlist_data = json.loads(request.body)
            wishlist_items = wishlist_data.get('items', [])
        except json.JSONDecodeError:
            pass
    
    # Get context variables for base template
    contact_info = ContactInfo.objects.first()
    menu_items = MenuItem.objects.all()
    sections = MenuSection.objects.all()
    links = MenuLink.objects.all()
    
    context = {
        'wishlist_items': wishlist_items,
        # Base template context
        'contact_info': contact_info,
        'menu_items': menu_items,
        'sections': sections,
        'links': links,
    }
    
    return render(request, 'pharmacy_site/wishlist.html', context)

def cart(request):
    return render(request, 'pharmacy_site/cart.html')

def signin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, email=email, password=password)
        
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'account')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid email or password')
            return render(request, 'pharmacy_site/signin.html')
    
    return render(request, 'pharmacy_site/signin.html')

@login_required
def account(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.phone_number = request.POST.get('phone_number', user.phone_number)
        user.address = request.POST.get('address', user.address)
        user.city = request.POST.get('city', user.city)
        user.state = request.POST.get('state', user.state)
        user.pincode = request.POST.get('pincode', user.pincode)
        user.date_of_birth = request.POST.get('date_of_birth', user.date_of_birth)
        user.gender = request.POST.get('gender', user.gender)
        
        if 'profile_picture' in request.FILES:
            user.profile_picture = request.FILES['profile_picture']
        
        user.save()
        messages.success(request, 'Profile updated successfully')
        return redirect('account')
    
    return render(request, 'pharmacy_site/account.html')

def signout(request):
    logout(request)
    return redirect('home')

def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('register')
        
        user = User.objects.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        
        login(request, user)
        return redirect('account')
    
    return render(request, 'pharmacy_site/register.html')

def placeholder_image(request, width, height):
    # Create a blank image with the specified dimensions
    img = Image.new('RGB', (int(width), int(height)), color='#f0f0f0')
    draw = ImageDraw.Draw(img)
    
    # Add some text to the image
    text = f"{width}x{height}"
    text_width = draw.textlength(text)
    text_height = 12
    x = (int(width) - text_width) / 2
    y = (int(height) - text_height) / 2
    draw.text((x, y), text, fill='#666666')
    
    # Save the image to a bytes buffer
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    
    return HttpResponse(buffer, content_type='image/png')

import uuid
import json
from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.urls import reverse
from django.contrib import messages
from django.utils.crypto import get_random_string
from django.conf import settings

from .models import PaymentMethod, Order, PaymentTransaction
# Assuming you have Cart model already defined
# from yourapp.models import Cart

@login_required
def checkout(request):
    """Display checkout page"""
    # Assuming you have Cart model where you can get the cart items
    # cart = get_object_or_404(Cart, user=request.user, is_active=True)
    
    # For testing, create a dummy cart total
    cart_total = 1500  # Replace with actual cart total calculation
    
    context = {
        'cart_total': cart_total,
        # 'cart_items': cart.items.all()  # Uncomment when you have cart model
    }
    return render(request, 'pharmacy_site/checkout.html', context)

@login_required
def payment_gateway(request):
    """Display payment gateway page with all payment options"""
    if request.method == 'POST':
        # Get order details from the form
        shipping_address = request.POST.get('shipping_address')
        billing_address = request.POST.get('billing_address')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        
        # Get cart and calculate total
        # cart = get_object_or_404(Cart, user=request.user, is_active=True)
        # total_amount = cart.get_total_price()
        
        # For testing without cart model
        total_amount = 1500  # Replace with actual cart total
        
        # Create order
        order = Order.objects.create(
            user=request.user,
            # cart=cart,  # Uncomment when you have cart model
            order_number=f"ORD-{get_random_string(length=12, allowed_chars='0123456789')}",
            status='payment_pending',
            total_amount=total_amount,
            shipping_address=shipping_address,
            billing_address=billing_address,
            phone=phone,
            email=email
        )
        
        # Store order_id in session for payment processing
        request.session['order_id'] = order.id
        
        # Redirect to payment method selection
        return redirect('select_payment_method')
    
    # Handle GET request - show checkout form
    return render(request, 'pharmacy_site/checkout.html')

@login_required
def select_payment_method(request):
    """Display payment method selection page"""
    # Get order from session
    order_id = request.session.get('order_id')
    if not order_id:
        messages.error(request, "Invalid order. Please try again.")
        return redirect('checkout')
    
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Get all active payment methods
    payment_methods = PaymentMethod.objects.filter(is_active=True)
    
    context = {
        'order': order,
        'payment_methods': payment_methods
    }
    return render(request, 'pharmacy_site/select_payment_method.html', context)

@login_required
def process_payment(request, payment_method_id):
    """Process payment based on selected payment method"""
    # Get order from session
    order_id = request.session.get('order_id')
    if not order_id:
        messages.error(request, "Invalid order. Please try again.")
        return redirect('checkout')
    
    order = get_object_or_404(Order, id=order_id, user=request.user)
    payment_method = get_object_or_404(PaymentMethod, id=payment_method_id)
    
    # Associate payment method with order
    order.payment_method = payment_method
    order.save()
    
    # Create payment transaction
    transaction = PaymentTransaction.objects.create(
        order=order,
        payment_method=payment_method,
        amount=order.total_amount,
        transaction_id=f"TXN-{uuid.uuid4().hex[:12].upper()}",
        status='pending'
    )
    
    # Store transaction ID in session
    request.session['transaction_id'] = transaction.id
    
    # Process payment based on payment method type
    if payment_method.payment_type == 'card':
        return redirect('card_payment')
    elif payment_method.payment_type == 'upi':
        return redirect('upi_payment')
    elif payment_method.payment_type == 'bank_transfer':
        return redirect('bank_transfer_payment')
    elif payment_method.payment_type == 'wallet':
        return redirect('wallet_payment')
    elif payment_method.payment_type == 'qr':
        return redirect('qr_payment')
    elif payment_method.payment_type == 'cod':
        # For COD, mark as payment pending but order confirmed
        order.status = 'pending'
        order.save()
        transaction.status = 'pending'
        transaction.save()
        messages.success(request, "Order placed successfully with Cash on Delivery!")
        return redirect('payment_success')
    
    # Default fallback
    return redirect('payment_instructions', payment_method_id=payment_method.id)

@login_required
def payment_instructions(request, payment_method_id):
    """Display payment instructions for selected payment method"""
    payment_method = get_object_or_404(PaymentMethod, id=payment_method_id)
    transaction_id = request.session.get('transaction_id')
    transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    context = {
        'payment_method': payment_method,
        'transaction': transaction,
        'order': transaction.order
    }
    return render(request, 'pharmacy_site/payment_instructions.html', context)

@login_required
def card_payment(request):
    """Handle credit/debit card payment"""
    transaction_id = request.session.get('transaction_id')
    transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    if request.method == 'POST':
        # This would typically integrate with a payment gateway API
        # For demonstration purposes, we'll simulate a successful payment
        success = True  # In real implementation, this would be based on gateway response
        
        if success:
            return handle_payment_success(request, transaction)
        else:
            return handle_payment_failure(request, transaction, "Card payment failed")
    
    return render(request, 'pharmacy_site/card_payment.html', {'transaction': transaction})

@login_required
def upi_payment(request):
    """Handle UPI payment"""
    transaction_id = request.session.get('transaction_id')
    transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    context = {
        'transaction': transaction,
        'upi_id': transaction.payment_method.name  # Replace with actual UPI ID field if different
    }
    return render(request, 'pharmacy_site/upi_payment.html', context)

@login_required
def qr_payment(request):
    """Handle QR code payment"""
    transaction_id = request.session.get('transaction_id')
    transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    context = {
        'transaction': transaction,
        'qr_code': transaction.payment_method.qr_code
    }
    return render(request, 'pharmacy_site/qr_payment.html', context)

@login_required
def bank_transfer_payment(request):
    """Handle bank transfer payment"""
    transaction_id = request.session.get('transaction_id')
    transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    context = {
        'transaction': transaction,
        'bank_details': {
            'bank_name': transaction.payment_method.bank_name,
            'account_number': transaction.payment_method.account_number,
            'account_name': transaction.payment_method.account_name,
            'ifsc_code': transaction.payment_method.ifsc_code,
        }
    }
    return render(request, 'pharmacy_site/bank_transfer.html', context)

@login_required
def wallet_payment(request):
    """Handle digital wallet payment"""
    transaction_id = request.session.get('transaction_id')
    transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    # This would redirect to the wallet provider or show QR code
    context = {
        'transaction': transaction,
    }
    return render(request, 'pharmacy_site/wallet_payment.html', context)

@login_required
@require_POST
def verify_payment(request):
    """Verify payment status - called by AJAX or manual confirmation"""
    transaction_id = request.session.get('transaction_id')
    transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    # Get payment reference from request
    payment_reference = request.POST.get('payment_reference', '')
    
    # In a real implementation, you would verify with the payment gateway
    # For demonstration, we'll simulate verification based on the reference
    if payment_reference:
        # Update transaction details
        transaction.transaction_id = payment_reference
        transaction.status = 'success'
        transaction.save()
        
        # Update order status
        order = transaction.order
        order.status = 'paid'
        order.transaction_id = payment_reference
        order.payment_date = datetime.now()
        order.save()
        
        # Success
        return JsonResponse({'status': 'success', 'redirect_url': reverse('payment_success')})
    else:
        transaction.status = 'failed'
        transaction.failure_reason = "Invalid payment reference"
        transaction.save()
        
        return JsonResponse({'status': 'failed', 'message': "Invalid payment reference", 'redirect_url': reverse('payment_failure')})

def handle_payment_success(request, transaction):
    """Handle successful payment"""
    # Update transaction status
    transaction.status = 'success'
    transaction.save()
    
    # Update order status
    order = transaction.order
    order.status = 'paid'
    order.transaction_id = transaction.transaction_id
    order.payment_date = datetime.now()
    order.save()
    
    # Clear session variables
    if 'order_id' in request.session:
        del request.session['order_id']
    if 'transaction_id' in request.session:
        del request.session['transaction_id']
    
    # Success message
    messages.success(request, "Payment successful! Your order has been confirmed.")
    return redirect('payment_success')

def handle_payment_failure(request, transaction, reason="Payment failed"):
    """Handle failed payment"""
    # Update transaction status
    transaction.status = 'failed'
    transaction.failure_reason = reason
    transaction.save()
    
    # Update order status
    order = transaction.order
    order.status = 'payment_pending'
    order.save()
    
    # Error message
    messages.error(request, reason)
    return redirect('payment_failure')

@login_required
def payment_success(request):
    """Display payment success page"""
    # Get the latest successful transaction for display
    transaction = None
    if 'transaction_id' in request.session:
        transaction_id = request.session.get('transaction_id')
        transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    return render(request, 'pharmacy_site/payment_success.html', {'transaction': transaction})

@login_required
def payment_failure(request):
    """Display payment failure page"""
    # Get the latest failed transaction for display
    transaction = None
    if 'transaction_id' in request.session:
        transaction_id = request.session.get('transaction_id')
        transaction = get_object_or_404(PaymentTransaction, id=transaction_id)
    
    return render(request, 'pharmacy_site/payment_failure.html', {'transaction': transaction})


