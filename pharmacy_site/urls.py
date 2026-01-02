from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('products/<int:pk>/', views.product_detail, name='product_detail'),
    path('api/search/', views.search_api, name='search_api'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('cart/', views.cart, name='cart'),
    path('account/', views.account, name='account'),
    path('signin/', views.signin, name='signin'),
    path('signout/', views.signout, name='signout'),
    path('register/', views.register, name='register'),
    path('api/placeholder/<int:width>/<int:height>/', views.placeholder_image, name='placeholder_image'),
     path('checkout/', views.checkout, name='checkout'),
    path('payment-gateway/', views.payment_gateway, name='payment_gateway'),
    path('select-payment-method/', views.select_payment_method, name='select_payment_method'),
    
    # Process payment based on selected method
    path('process-payment/<int:payment_method_id>/', views.process_payment, name='process_payment'),
    path('payment-instructions/<int:payment_method_id>/', views.payment_instructions, name='payment_instructions'),
    
    # Payment method specific pages
    path('card-payment/', views.card_payment, name='card_payment'),
    path('upi-payment/', views.upi_payment, name='upi_payment'),
    path('qr-payment/', views.qr_payment, name='qr_payment'),
    path('bank-transfer-payment/', views.bank_transfer_payment, name='bank_transfer_payment'),
    path('wallet-payment/', views.wallet_payment, name='wallet_payment'),
    
    # Payment verification
    path('verify-payment/', views.verify_payment, name='verify_payment'),
    
    # Payment result pages
    path('payment-success/', views.payment_success, name='payment_success'),
    path('payment-failure/', views.payment_failure, name='payment_failure'),
]

