from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MazeViewSet

router = DefaultRouter()
router.register('mazes', MazeViewSet, basename='maze')

urlpatterns = [
    path('', include(router.urls)),
]
