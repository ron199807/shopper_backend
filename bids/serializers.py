from rest_framework import serializers
from .models import Bid


class BidSerializer(serializers.ModelSerializer):
    shopper = serializers.ReadOnlyField(source="shopper.username")

    class Meta:
        model = Bid
        fields = (
            "id", "listing", "shopper", "amount", "estimated_time_minutes",
            "message", "status", "created_at",
        )
        read_only_fields = ("status", "shopper")