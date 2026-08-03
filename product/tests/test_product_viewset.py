import json

from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from order.factories import UserFactory
from product.factories import CategoryFactory, ProductFactory
from product.models import Product


class TestProductViewSet(APITestCase):
    def setUp(self):
        self.user = UserFactory()
        self.token = Token.objects.create(user=self.user)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Token {self.token.key}"
        )

        self.product = ProductFactory(
            title="pro controller",
            price=200,
        )

    def test_get_all_product(self):
        response = self.client.get(
            reverse(
                "product-list",
                kwargs={"version": "v1"},
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        product_data = response.json()
        first_product = product_data["results"][0]

        self.assertEqual(
            first_product["title"],
            self.product.title,
        )
        self.assertEqual(
            first_product["price"],
            self.product.price,
        )
        self.assertEqual(
            first_product["active"],
            self.product.active,
        )

    def test_create_product(self):
        category = CategoryFactory()

        data = {
            "title": "notebook",
            "description": "Notebook para testes",
            "price": 800,
            "active": True,
            "categories_id": [category.id],
        }

        response = self.client.post(
            reverse(
                "product-list",
                kwargs={"version": "v1"},
            ),
            data=json.dumps(data),
            content_type="application/json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
            response.data,
        )

        created_product = Product.objects.get(
            title="notebook"
        )

        self.assertEqual(created_product.title, "notebook")
        self.assertEqual(created_product.price, 800)
        self.assertTrue(
            created_product.category.filter(
                id=category.id
            ).exists()
        )