from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, MeViewSet

router = DefaultRouter()
router.register('bookshop', BookViewSet)
router.register('me', MeViewSet, basename='me')

urlpatterns = [
    path('', include(router.urls)),
    path('me/', MeViewSet.as_view({'get': 'list'}), name='me-profile'),
]