from django.db import migrations


def seed_products(apps, schema_editor):
    Product = apps.get_model('shop', 'Product')
    products = [
        {
            'name': 'Astra Headphones',
            'slug': 'astra-headphones',
            'description': 'Wireless over-ear headphones with active noise cancellation and deep bass.',
            'price': 129.99,
            'stock': 24,
        },
        {
            'name': 'Pulse Smart Watch',
            'slug': 'pulse-smart-watch',
            'description': 'Track workouts, messages, and heart rate with a bright always-on display.',
            'price': 89.99,
            'stock': 18,
        },
        {
            'name': 'Nimbus Backpack',
            'slug': 'nimbus-backpack',
            'description': 'Minimal weather-resistant backpack with a laptop sleeve and secure pockets.',
            'price': 64.50,
            'stock': 32,
        },
    ]

    for product_data in products:
        Product.objects.get_or_create(slug=product_data['slug'], defaults=product_data)


def unseed_products(apps, schema_editor):
    Product = apps.get_model('shop', 'Product')
    Product.objects.filter(slug__in=['astra-headphones', 'pulse-smart-watch', 'nimbus-backpack']).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('shop', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_products, unseed_products),
    ]
