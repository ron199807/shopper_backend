from rest_framework import viewsets, permissions
from listings.models import ShoppingList
from .models import TrackingEvent
from .serializers import TrackingEventSerializer


class TrackingViewSet(viewsets.ModelViewSet):
    serializer_class = TrackingEventSerializer
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        user = self.request.user
        qs = TrackingEvent.objects.all()
        if user.role == "shopper":
            return qs.filter(shopper=user)
        return qs.filter(listing__client=user)

    def perform_create(self, serializer):
        listing = serializer.validated_data["listing"]
        if listing.assigned_shopper != self.request.user:
            raise permissions.PermissionDenied("You are not assigned to this listing.")

        event = serializer.save(shopper=self.request.user)

        # Auto-sync the listing status
        if event.stage == TrackingEvent.Stage.PURCHASED:
            listing.status = ShoppingList.Status.PURCHASED
        elif event.stage == TrackingEvent.Stage.IN_TRANSIT:
            listing.status = ShoppingList.Status.DELIVERING
        elif event.stage == TrackingEvent.Stage.DELIVERED:
            listing.status = ShoppingList.Status.COMPLETED
        elif event.stage == TrackingEvent.Stage.STARTED:
            listing.status = ShoppingList.Status.PURCHASING
        listing.save(update_fields=["status"])