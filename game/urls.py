from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MazeViewSet, GameSessionViewSet

router = DefaultRouter()
router.register('mazes', MazeViewSet, basename='maze')
router.register('sessions', GameSessionViewSet, basename='session')

urlpatterns = [
    path('', include(router.urls)),
]
