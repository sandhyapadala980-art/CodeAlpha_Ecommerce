from decimal import Decimal

from .models import Product


def cart_count(request):
    cart = request.session.get('cart', {})
    item_count = sum(int(quantity) for quantity in cart.values())
    subtotal = Decimal('0.00')

    for product_id, quantity in cart.items():
        product = Product.objects.filter(id=product_id).first()
        if product:
            subtotal += product.price * int(quantity)

    return {'cart_count': item_count, 'cart_subtotal': subtotal}