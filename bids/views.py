from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from listings.models import ShoppingList
from .models import Bid
from .serializers import BidSerializer


class IsShopper(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "shopper"


class BidViewSet(viewsets.ModelViewSet):
    serializer_class = BidSerializer
    permission_classes = [IsShopper]

    def get_queryset(self):
        return Bid.objects.filter(shopper=self.request.user).order_by("-created_at")

    def perform_create(self, serializer):
        listing = serializer.validated_data["listing"]
        if listing.status != ShoppingList.Status.OPEN:
            raise serializers.ValidationError("This listing is not open for bids.")
        serializer.save(shopper=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def accept(self, request, pk=None):
        bid = self.get_object()
        if request.user != bid.listing.client:
            return Response({"detail": "Not your listing."}, status=403)
        if bid.listing.status != ShoppingList.Status.OPEN:
            return Response({"detail": "Listing already assigned."}, status=400)

        with transaction.atomic():
            bid.status = Bid.Status.ACCEPTED
            bid.save()
            bid.listing.bids.exclude(pk=bid.pk).update(status=Bid.Status.REJECTED)
            bid.listing.assigned_shopper = bid.shopper
            bid.listing.status = ShoppingList.Status.ASSIGNED
            bid.listing.save()

        return Response(BidSerializer(bid).data)