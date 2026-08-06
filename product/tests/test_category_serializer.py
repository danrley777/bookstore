import pytest

from product.factories import CategoryFactory
from product.models import Category
from product.serializers.category_serializer import CategorySerializer


@pytest.mark.django_db
def test_category_serializer_output():
    category = CategoryFactory(
        title="Eletrônicos",
        slug="eletronicos",
        description="Produtos eletrônicos",
        active=True,
    )

    serializer = CategorySerializer(category)

    assert serializer.data == {
        "title": "Eletrônicos",
        "slug": "eletronicos",
        "description": "Produtos eletrônicos",
        "active": True,
    }


@pytest.mark.django_db
def test_category_serializer_create():
    category_data = {
        "title": "Livros",
        "slug": "livros",
        "description": "Livros e materiais de leitura",
        "active": True,
    }

    serializer = CategorySerializer(data=category_data)

    assert serializer.is_valid(), serializer.errors

    category = serializer.save()

    assert isinstance(category, Category)
    assert category.title == "Livros"
    assert category.slug == "livros"
    assert category.description == "Livros e materiais de leitura"
    assert category.active is True
    assert Category.objects.filter(slug="livros").exists()