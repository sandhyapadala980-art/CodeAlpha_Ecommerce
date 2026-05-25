from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import CheckoutForm, SignUpForm
from .models import Order, OrderItem, Product


def get_cart(request):
	return request.session.get('cart', {})


def save_cart(request, cart):
	request.session['cart'] = cart
	request.session.modified = True


def cart_items(request):
	cart = get_cart(request)
	items = []
	total = Decimal('0.00')
	count = 0

	for product_id, quantity in cart.items():
		product = Product.objects.filter(id=product_id).first()
		if not product:
			continue
		quantity = int(quantity)
		subtotal = product.price * quantity
		total += subtotal
		count += quantity
		items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})

	return items, total, count


def product_list(request):
	products = Product.objects.filter(is_active=True)
	return render(request, 'shop/product_list.html', {'products': products})


def product_detail(request, slug):
	product = get_object_or_404(Product, slug=slug, is_active=True)
	return render(request, 'shop/product_detail.html', {'product': product})


def add_to_cart(request, product_id):
	product = get_object_or_404(Product, id=product_id, is_active=True)
	cart = get_cart(request)
	cart[str(product.id)] = cart.get(str(product.id), 0) + 1
	save_cart(request, cart)
	messages.success(request, f'{product.name} added to your cart.')
	return redirect(request.POST.get('next') or reverse('cart_detail'))


def update_cart(request, product_id):
	if request.method != 'POST':
		return redirect('cart_detail')

	cart = get_cart(request)
	product_key = str(product_id)
	quantity = int(request.POST.get('quantity', 1))

	if quantity <= 0:
		cart.pop(product_key, None)
	else:
		cart[product_key] = quantity

	save_cart(request, cart)
	messages.info(request, 'Cart updated.')
	return redirect('cart_detail')


def remove_from_cart(request, product_id):
	cart = get_cart(request)
	cart.pop(str(product_id), None)
	save_cart(request, cart)
	messages.info(request, 'Item removed from your cart.')
	return redirect('cart_detail')


def cart_detail(request):
	items, total, count = cart_items(request)
	return render(request, 'shop/cart_detail.html', {'items': items, 'total': total, 'count': count})


@login_required
def checkout(request):
	items, total, count = cart_items(request)
	if not items:
		messages.warning(request, 'Your cart is empty.')
		return redirect('product_list')

	if request.method == 'POST':
		form = CheckoutForm(request.POST)
		if form.is_valid():
			with transaction.atomic():
				order = form.save(commit=False)
				order.user = request.user
				order.total_amount = total
				order.save()

				for item in items:
					OrderItem.objects.create(
						order=order,
						product=item['product'],
						quantity=item['quantity'],
						unit_price=item['product'].price,
					)

				save_cart(request, {})

			return redirect('order_success', order_id=order.id)
	else:
		form = CheckoutForm(initial={
			'full_name': request.user.get_full_name() or request.user.username,
			'email': request.user.email,
		})

	return render(request, 'shop/checkout.html', {'form': form, 'items': items, 'total': total, 'count': count})


@login_required
def order_success(request, order_id):
	order = get_object_or_404(Order, id=order_id, user=request.user)
	return render(request, 'shop/order_success.html', {'order': order})


def register(request):
	if request.method == 'POST':
		form = SignUpForm(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request, 'Account created. You can log in now.')
			return redirect('login')
	else:
		form = SignUpForm()
	return render(request, 'registration/register.html', {'form': form})


@login_required
def profile(request):
	orders = request.user.orders.prefetch_related('items__product')
	return render(request, 'shop/profile.html', {'orders': orders})
