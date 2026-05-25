from django.contrib import admin

from .models import Order, OrderItem, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('name', 'price', 'stock', 'is_active')
	list_filter = ('is_active',)
	search_fields = ('name',)
	prepopulated_fields = {'slug': ('name',)}


class OrderItemInline(admin.TabularInline):
	model = OrderItem
	extra = 0
	readonly_fields = ('unit_price',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ('id', 'user', 'full_name', 'total_amount', 'status', 'created_at')
	list_filter = ('status', 'created_at')
	search_fields = ('full_name', 'email', 'user__username')
	inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
	list_display = ('order', 'product', 'quantity', 'unit_price')
