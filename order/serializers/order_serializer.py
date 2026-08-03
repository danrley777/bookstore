from rest_framework import serializers

from order.models import Order
from product.serializers.product_serializer import ProductSerializer


class OrderSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True, many=True)
    total = serializers.SerializerMethodField()

    def get_total(self, instance):
        return sum(
            product.price or 0
            for product in instance.product.all()
        )

    class Meta:
        model = Order
        fields = [
            "user",
            "product",
            "total",
        ]