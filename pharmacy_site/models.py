from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils.translation import gettext_lazy as _

class ContactInfo(models.Model):
    phone_number = models.CharField(max_length=20, help_text="Enter phone number with country code")
    email = models.EmailField(help_text="Enter email address")
    address = models.TextField(help_text="Enter complete address")
    is_active = models.BooleanField(default=True, help_text="Set to True to display this contact info")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Contact Information"
        verbose_name_plural = "Contact Information"

    def __str__(self):
        return f"{self.phone_number} - {self.email}"

class MenuItem(models.Model):
    title = models.CharField(max_length=100)
    url = models.CharField(max_length=200, blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = "Menu Item"
        verbose_name_plural = "Menu Items"

    def __str__(self):
        return self.title

class MenuSection(models.Model):
    title = models.CharField(max_length=100)
    menu_item = models.ForeignKey(MenuItem, related_name='sections', on_delete=models.CASCADE)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = "Menu Section"
        verbose_name_plural = "Menu Sections"

    def __str__(self):
        return f"{self.menu_item.title} - {self.title}"

class MenuLink(models.Model):
    section = models.ForeignKey(MenuSection, on_delete=models.CASCADE, related_name='links')
    title = models.CharField(max_length=100)
    url = models.CharField(max_length=200, blank=True, default='#')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = "Menu Link"
        verbose_name_plural = "Menu Links"

    def __str__(self):
        return self.title

class Hero(models.Model):
    title = models.CharField(max_length=200, help_text="Main heading for the hero section")
    subtitle = models.TextField(help_text="Subtext below the main heading")
    button_text = models.CharField(max_length=50, default="Shop Now", help_text="Text to display on the button")
    button_link = models.CharField(max_length=200, blank=True, null=True, help_text="URL for the button (optional)")
    is_active = models.BooleanField(default=False, help_text="Only one hero section can be active at a time")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.is_active:
            # Set all other instances to inactive
            Hero.objects.exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Sections"

    def __str__(self):
        return self.title

class Feature(models.Model):
    icon = models.CharField(max_length=50, help_text="Font Awesome icon class (e.g., fas fa-pills)")
    title = models.CharField(max_length=100, help_text="Feature title")
    description = models.TextField(help_text="Feature description")
    order = models.IntegerField(default=0, help_text="Order of appearance")
    is_active = models.BooleanField(default=True, help_text="Whether to display this feature")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = "Feature"
        verbose_name_plural = "Features"

    def __str__(self):
        return self.title

class Advertisement(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='advertisements/')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Advertisement'
        verbose_name_plural = 'Advertisements'

    def __str__(self):
        return self.title

class Advertisement2(models.Model):
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='advertisements2/')
    button_text = models.CharField(max_length=50, default="Shop Now")
    button_link = models.CharField(max_length=200, default="#")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Advertisement 2'
        verbose_name_plural = 'Advertisement 2'

    def __str__(self):
        return self.title

class Brand(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='brands/')
    website_url = models.URLField(blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Brand'
        verbose_name_plural = 'Brands'

    def __str__(self):
        return self.name

class Category(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories/')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.title

class Product(models.Model):
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    original_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    image = models.ImageField(upload_to='products/')
    is_popular = models.BooleanField(default=False)
    category = models.CharField(max_length=100)
    pack_size = models.CharField(max_length=100)
    prescription_required = models.BooleanField(default=False)
    sku = models.CharField(max_length=50, unique=True)
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.brand} - {self.name}"

    def get_discount_percentage(self):
        if self.original_price > self.price:
            return round(((self.original_price - self.price) / self.original_price) * 100)
        return 0

    class Meta:
        ordering = ['-is_popular', '-created_at']

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, **extra_fields)

    def get_by_natural_key(self, email):
        return self.get(email=email)

class User(AbstractUser):
    username = None
    email = models.EmailField(_('email address'), unique=True)
    phone_number = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    pincode = models.CharField(max_length=10, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=[
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other')
    ], blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email


from django.db import models
from django.utils.translation import gettext_lazy as _

class PaymentMethod(models.Model):
    """Model to store different payment methods available to customers"""
    
    PAYMENT_TYPE_CHOICES = [
        ('card', _('Credit/Debit Card')),
        ('upi', _('UPI')),
        ('bank_transfer', _('Bank Transfer')),
        ('wallet', _('Digital Wallet')),
        ('qr', _('QR Code Payment')),
        ('cod', _('Cash on Delivery')),
    ]
    
    name = models.CharField(_('Payment Method Name'), max_length=100)
    payment_type = models.CharField(_('Payment Type'), max_length=20, choices=PAYMENT_TYPE_CHOICES)
    description = models.TextField(_('Description'), blank=True)
    instructions = models.TextField(_('Payment Instructions'), blank=True)
    image = models.ImageField(_('Payment Icon/Logo'), upload_to='payment_methods/', blank=True, null=True)
    is_active = models.BooleanField(_('Active'), default=True)
    
    # For QR code payment methods
    qr_code = models.ImageField(_('QR Code Image'), upload_to='payment_qr_codes/', blank=True, null=True)
    
    # For bank transfer payment methods
    bank_name = models.CharField(_('Bank Name'), max_length=100, blank=True)
    account_number = models.CharField(_('Account Number'), max_length=50, blank=True)
    account_name = models.CharField(_('Account Holder Name'), max_length=100, blank=True)
    ifsc_code = models.CharField(_('IFSC Code'), max_length=20, blank=True)
    
    # For online payment integration
    api_key = models.CharField(_('API Key'), max_length=255, blank=True)
    secret_key = models.CharField(_('Secret Key'), max_length=255, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('Payment Method')
        verbose_name_plural = _('Payment Methods')
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Order(models.Model):
    """Model to store order information"""
    
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('processing', _('Processing')),
        ('payment_pending', _('Payment Pending')),
        ('paid', _('Paid')),
        ('failed', _('Payment Failed')),
        ('completed', _('Completed')),
        ('cancelled', _('Cancelled')),
    ]
    
    # Add relations to your existing User and Cart models
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    # If you have a cart model, uncomment this:
    # cart = models.OneToOneField('yourapp.Cart', on_delete=models.SET_NULL, null=True, blank=True)
    
    order_number = models.CharField(_('Order Number'), max_length=20, unique=True)
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    total_amount = models.DecimalField(_('Total Amount'), max_digits=10, decimal_places=2)
    payment_method = models.ForeignKey(PaymentMethod, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Customer information
    shipping_address = models.TextField(_('Shipping Address'))
    billing_address = models.TextField(_('Billing Address'))
    phone = models.CharField(_('Phone'), max_length=20)
    email = models.EmailField(_('Email'))
    
    # Payment information
    transaction_id = models.CharField(_('Transaction ID'), max_length=100, blank=True, null=True)
    payment_date = models.DateTimeField(_('Payment Date'), blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('Order')
        verbose_name_plural = _('Orders')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Order #{self.order_number}"


class PaymentTransaction(models.Model):
    """Model to store payment transaction details"""
    
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('processing', _('Processing')),
        ('success', _('Success')),
        ('failed', _('Failed')),
        ('refunded', _('Refunded')),
    ]
    
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='transactions')
    payment_method = models.ForeignKey(PaymentMethod, on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(_('Amount'), max_digits=10, decimal_places=2)
    transaction_id = models.CharField(_('Transaction ID'), max_length=100, blank=True, null=True)
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    
    gateway_response = models.JSONField(_('Gateway Response'), blank=True, null=True)
    failure_reason = models.TextField(_('Failure Reason'), blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('Payment Transaction')
        verbose_name_plural = _('Payment Transactions')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Transaction {self.transaction_id} for Order #{self.order.order_number}"

