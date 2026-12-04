import uuid
from django.conf import settings
from django.db import models


class ShoppingList(models.Model):
    class Status(models.TextChoices):
        OPEN = "open", "Open for bids"
        ASSIGNED = "assigned", "Shopper selected"
        PURCHASING = "purchasing", "Purchasing"
        PURCHASED = "purchased", "Purchased"
        DELIVERING = "delivering", "Delivering"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    client = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lists"
    )
    title = models.CharField(max_length=200)
    items = models.JSONField(help_text="List of item names/quantities")
    location = models.CharField(max_length=255)
    notes = models.TextField(blank=True)
    budget = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.OPEN)
    assigned_shopper = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_lists",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.status})"