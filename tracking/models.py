from django.conf import settings
from django.db import models
from listings.models import ShoppingList


class TrackingEvent(models.Model):
    class Stage(models.TextChoices):
        STARTED = "started", "Started shopping"
        PURCHASED = "purchased", "Items purchased"
        IN_TRANSIT = "in_transit", "In transit"
        DELIVERED = "delivered", "Delivered"

    listing = models.ForeignKey(
        ShoppingList, on_delete=models.CASCADE, related_name="tracking_events"
    )
    shopper = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    stage = models.CharField(max_length=15, choices=Stage.choices)
    note = models.TextField(blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]