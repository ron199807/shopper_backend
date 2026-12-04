from rest_framework import serializers
from .models import TrackingEvent


class TrackingEventSerializer(serializers.ModelSerializer):
    shopper = serializers.ReadOnlyField(source="shopper.username")

    class Meta:
        model = TrackingEvent
        fields = (
            "id", "listing", "shopper", "stage",
            "note", "latitude", "longitude", "created_at",
        )
        read_only_fields = ("shopper",)