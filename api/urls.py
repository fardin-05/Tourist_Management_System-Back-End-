from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TravelGuideViewSet, TravelerViewSet

router = DefaultRouter()
router.register(r'travel-guides', TravelGuideViewSet, basename='travel-guide')
router.register(r'travelers',TravelerViewSet, basename='traveler')


urlpatterns = [
    path('',include(router.urls)),
    
]
