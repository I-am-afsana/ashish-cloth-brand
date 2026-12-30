from django.db import migrations


PRODUCTS = [
    {
        'name': 'Linen Blend Shirt',
        'category': 'Women',
        'price': '1299.00',
        'old_price': '1599.00',
        'image_url': 'https://images.unsplash.com/photo-1529139574466-a303027c1d8b?auto=format&fit=crop&w=900&q=80',
        'description': 'A lightweight linen-blend shirt for effortless everyday style.',
    },
    {
        'name': 'Floral Midi Dress',
        'category': 'Women',
        'price': '1899.00',
        'old_price': '2299.00',
        'image_url': 'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=900&q=80',
        'description': 'A flowing midi dress with a soft floral look.',
    },
    {
        'name': 'Everyday Wide-Leg Trousers',
        'category': 'Women',
        'price': '1499.00',
        'old_price': '1799.00',
        'image_url': 'https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=900&q=80',
        'description': 'Comfortable wide-leg trousers made for day-to-day wear.',
    },
    {
        'name': 'Oxford Casual Shirt',
        'category': 'Men',
        'price': '1399.00',
        'old_price': '1699.00',
        'image_url': 'https://images.unsplash.com/photo-1618354691373-d851c5c3a990?auto=format&fit=crop&w=900&q=80',
        'description': 'A versatile button-down shirt for workdays and weekends.',
    },
    {
        'name': 'Classic Knit Polo',
        'category': 'Men',
        'price': '999.00',
        'old_price': '1299.00',
        'image_url': 'https://images.unsplash.com/photo-1516257984-b1b4d707412e?auto=format&fit=crop&w=900&q=80',
        'description': 'A clean, easy-to-style polo with a comfortable knit feel.',
    },
    {
        'name': 'Tapered Chino Pants',
        'category': 'Men',
        'price': '1599.00',
        'old_price': '1899.00',
        'image_url': 'https://images.unsplash.com/photo-1617137968427-85924c800a22?auto=format&fit=crop&w=900&q=80',
        'description': 'Smart tapered chinos with comfort for all-day wear.',
    },
    {
        'name': 'Playtime Cotton Tee',
        'category': 'Kids',
        'price': '499.00',
        'old_price': '699.00',
        'image_url': 'https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?auto=format&fit=crop&w=900&q=80',
        'description': 'A soft cotton tee made for busy days and playtime.',
    },
    {
        'name': 'Bright Day Dress',
        'category': 'Kids',
        'price': '799.00',
        'old_price': '999.00',
        'image_url': 'https://images.unsplash.com/photo-1503919005314-30d93d07d823?auto=format&fit=crop&w=900&q=80',
        'description': 'A cheerful, comfortable dress for little ones.',
    },
    {
        'name': 'Comfy Denim Overalls',
        'category': 'Kids',
        'price': '1099.00',
        'old_price': '1399.00',
        'image_url': 'https://images.unsplash.com/photo-1516627145497-ae6968895b74?auto=format&fit=crop&w=900&q=80',
        'description': 'Easy-to-layer denim overalls for everyday adventures.',
    },
    {
        'name': 'Structured Tote Bag',
        'category': 'Accessories',
        'price': '1299.00',
        'old_price': '1599.00',
        'image_url': 'https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=900&q=80',
        'description': 'A roomy structured tote to carry your daily essentials.',
    },
    {
        'name': 'Minimal Analog Watch',
        'category': 'Accessories',
        'price': '1999.00',
        'old_price': '2499.00',
        'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=900&q=80',
        'description': 'A minimal timepiece that pairs easily with any outfit.',
    },
    {
        'name': 'Everyday Sneakers',
        'category': 'Accessories',
        'price': '1799.00',
        'old_price': '2199.00',
        'image_url': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=900&q=80',
        'description': 'Lightweight everyday sneakers with a sporty finish.',
    },
]


def add_products(apps, schema_editor):
    Product = apps.get_model('home', 'Product')
    categories = {product['category'] for product in PRODUCTS}

    for category in categories:
        if Product.objects.filter(category=category).exists():
            continue

        Product.objects.bulk_create(
            Product(**product)
            for product in PRODUCTS
            if product['category'] == category
        )


def remove_products(apps, schema_editor):
    Product = apps.get_model('home', 'Product')
    Product.objects.filter(name__in=[product['name'] for product in PRODUCTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('home', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(add_products, remove_products),
    ]
