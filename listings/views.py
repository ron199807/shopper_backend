from rest_framework import viewsets, permissions
from .models import ShoppingList
from .serializers import ShoppingListSerializer


class IsClient(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "client"


class ShoppingListViewSet(viewsets.ModelViewSet):
    serializer_class = ShoppingListSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == "client":
            return ShoppingList.objects.filter(client=user).order_by("-created_at")
        return ShoppingList.objects.filter(status="open").order_by("-created_at")

    def get_permissions(self):
        if self.action in ("create", "update", "partial_update", "destroy"):
            return [IsClient()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(client=self.request.user)