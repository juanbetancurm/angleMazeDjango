from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Maze
from .serializers import MazeSerializer



# Create your views here.
class MazeViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Maze.objects.all()
    serializer_class = MazeSerializer

    def list(self, request):
        mazes = self.get_queryset()
        serializer = self.get_serializer(mazes, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        maze = self.get_object()
        serializer = self.get_serializer(maze)
        return Response(serializer.data)