from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from order.factories import UserFactory
from product.factories import CategoryFactory
from product.models import Category


class TestCategoryViewSet(APITestCase):
    def setUp(self):
        self.user = UserFactory()

        self.client.force_authenticate(user=self.user)

        self.category = CategoryFactory(
            title="books",
            slug="books",
        )

    def test_get_all_category(self):
        response = self.client.get(
            reverse(
                "category-list",
                kwargs={"version": "v1"},
            )
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK,
            response.data,
        )

        category_data = response.json()
        first_category = category_data["results"][0]

        self.assertEqual(
            first_category["title"],
            self.category.title,
        )

        self.assertEqual(
            first_category["slug"],
            self.category.slug,
        )

    def test_create_category(self):
        data = {
            "title": "technology",
            "slug": "technology",
            "description": "Technology products",
            "active": True,
        }

        response = self.client.post(
            reverse(
                "category-list",
                kwargs={"version": "v1"},
            ),
            data=data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
            response.data,
        )

        created_category = Category.objects.get(
            slug="technology"
        )

        self.assertEqual(
            created_category.title,
            "technology",
        )

        self.assertEqual(
            created_category.slug,
            "technology",
        )

        self.assertTrue(created_category.active)