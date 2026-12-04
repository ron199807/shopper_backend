from rest_framework import serializers
from .models import ShoppingList


class ShoppingListSerializer(serializers.ModelSerializer):
    client = serializers.ReadOnlyField(source="client.username")

    class Meta:
        model = ShoppingList
        fields = (
            "id", "client", "title", "items", "location", "notes",
            "budget", "status", "assigned_shopper", "created_at", "updated_at",
        )
        read_only_fields = ("status", "assigned_shopper", "client")