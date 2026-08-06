import json

from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from order.factories import OrderFactory, UserFactory
from order.models import Order
from product.factories import CategoryFactory, ProductFactory


class TestOrderViewSet(APITestCase):
    def setUp(self):
        self.user = UserFactory()
        self.token = Token.objects.create(user=self.user)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Token {self.token.key}"
        )

        self.category = CategoryFactory(
            title="technology"
        )

        self.product = ProductFactory(
            title="mouse",
            price=100,
            category=[self.category],
        )

        self.order = OrderFactory(
            user=self.user,
            product=[self.product],
        )

    def test_order(self):
        response = self.client.get(
            reverse(
                "order-list",
                kwargs={"version": "v1"},
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
        )

        order_data = response.json()
        product_data = order_data["results"][0]["product"][0]

        self.assertEqual(
            product_data["title"],
            self.product.title,
        )
        self.assertEqual(
            product_data["price"],
            self.product.price,
        )
        self.assertEqual(
            product_data["active"],
            self.product.active,
        )
        self.assertEqual(
            product_data["category"][0]["title"],
            self.category.title,
        )

    def test_create_order(self):
        user = UserFactory()
        product = ProductFactory()

        data = {
            "products_id": [product.id],
            "user": user.id,
        }

        response = self.client.post(
            reverse(
                "order-list",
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

        created_order = Order.objects.get(user=user)

        self.assertTrue(
            created_order.product.filter(
                id=product.id
            ).exists()
        )