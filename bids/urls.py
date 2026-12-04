from rest_framework.routers import DefaultRouter
from .views import BidViewSet

router = DefaultRouter()
router.register("bids", BidViewSet, basename="bid")
urlpatterns = router.urls