from django.contrib import admin
from .models import (
    ContactInfo, MenuItem, MenuSection, MenuLink,
    Hero, Feature, Advertisement, Category,
    Advertisement2, Brand, Product
)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'price', 'is_popular', 'category', 'stock')
    list_filter = ('is_popular', 'category', 'brand', 'prescription_required')
    search_fields = ('name', 'brand', 'category', 'sku')
    list_editable = ('price', 'is_popular', 'stock')
    ordering = ('-is_popular', '-created_at')

@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('phone_number', 'email', 'address', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('phone_number', 'email', 'address')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Content', {
            'fields': ('icon', 'title', 'description')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

class MenuLinkInline(admin.TabularInline):
    model = MenuLink
    extra = 1

class MenuSectionInline(admin.TabularInline):
    model = MenuSection
    extra = 1

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title',)
    inlines = [MenuSectionInline]
    readonly_fields = ('created_at', 'updated_at')

@admin.register(MenuSection)
class MenuSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'menu_item', 'order', 'is_active')
    list_filter = ('is_active', 'menu_item')
    search_fields = ('title', 'menu_item__title')
    inlines = [MenuLinkInline]
    readonly_fields = ('created_at', 'updated_at')

@admin.register(MenuLink)
class MenuLinkAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'section', 'order', 'is_active')
    list_filter = ('is_active', 'section__menu_item')
    search_fields = ('title', 'url', 'section__title')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'created_at', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'subtitle')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'button_text', 'button_link')
        }),
        ('Settings', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('title',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Content', {
            'fields': ('title', 'image')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Advertisement2)
class Advertisement2Admin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'order', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'subtitle', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Content', {
            'fields': ('title', 'subtitle', 'description', 'image', 'button_text', 'button_link')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Content', {
            'fields': ('name', 'logo', 'website_url')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('title',)
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Content', {
            'fields': ('title', 'image')
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

from django.contrib import admin
from django.utils.html import format_html
from .models import PaymentMethod, Order, PaymentTransaction

@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ('name', 'payment_type', 'display_image', 'is_active', 'created_at')
    list_filter = ('payment_type', 'is_active')
    search_fields = ('name', 'description')
    fieldsets = (
        (None, {
            'fields': ('name', 'payment_type', 'description', 'instructions', 'image', 'is_active')
        }),
        ('QR Code', {
            'fields': ('qr_code',),
            'classes': ('collapse',),
        }),
        ('Bank Details', {
            'fields': ('bank_name', 'account_number', 'account_name', 'ifsc_code'),
            'classes': ('collapse',),
        }),
        ('API Integration', {
            'fields': ('api_key', 'secret_key'),
            'classes': ('collapse',),
        }),
    )
    
    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return '—'
    display_image.short_description = 'Image'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'user', 'status', 'total_amount', 'payment_method', 'created_at')
    list_filter = ('status', 'payment_method')
    search_fields = ('order_number', 'user__username', 'email', 'phone')
    readonly_fields = ('order_number', 'transaction_id', 'payment_date')
    fieldsets = (
        (None, {
            'fields': ('user', 'order_number', 'status', 'total_amount', 'payment_method')
        }),
        ('Customer Information', {
            'fields': ('shipping_address', 'billing_address', 'phone', 'email'),
        }),
        ('Payment Information', {
            'fields': ('transaction_id', 'payment_date'),
        }),
    )


@admin.register(PaymentTransaction)
class PaymentTransactionAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'order', 'payment_method', 'amount', 'status', 'created_at')
    list_filter = ('status', 'payment_method')
    search_fields = ('transaction_id', 'order__order_number')
    readonly_fields = ('transaction_id', 'gateway_response', 'failure_reason')
    fieldsets = (
        (None, {
            'fields': ('order', 'payment_method', 'amount', 'transaction_id', 'status')
        }),
        ('Gateway Details', {
            'fields': ('gateway_response', 'failure_reason'),
            'classes': ('collapse',),
        }),
    )