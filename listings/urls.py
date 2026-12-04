from rest_framework.routers import DefaultRouter
from .views import ShoppingListViewSet

router = DefaultRouter()
router.register("lists", ShoppingListViewSet, basename="list")

urlpatterns = router.urls