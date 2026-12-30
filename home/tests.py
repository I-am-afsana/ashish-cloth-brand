from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Cart, Order, Product, Wishlist


class ProductCatalogTests(TestCase):
    def test_each_category_has_products_on_the_shop_page(self):
        for category, _ in Product.CATEGORY_CHOICES:
            with self.subTest(category=category):
                products = Product.objects.filter(category=category)
                self.assertEqual(products.count(), 3)

                response = self.client.get(reverse('shop'), {'category': category})

                self.assertEqual(response.status_code, 200)
                for product in products:
                    self.assertContains(response, product.name)

    def test_anonymous_cart_action_redirects_to_custom_login(self):
        response = self.client.get(reverse('add_cart', args=[2]))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('add_cart', args=[2])}",
        )


class AdminManagementTests(TestCase):
    def test_superuser_can_open_all_management_pages(self):
        user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(user)

        models = (Product, Order, Cart, Wishlist, get_user_model())
        for model in models:
            with self.subTest(model=model.__name__):
                url_name = f'admin:{model._meta.app_label}_{model._meta.model_name}_changelist'
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
