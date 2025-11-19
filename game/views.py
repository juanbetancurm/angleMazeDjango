from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Maze, GameSession
from .serializers import (
    MazeSerializer,
    GameSessionSerializer,
    StartGameSerializer,
    CompleteGameSerializer
)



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


class GameSessionViewSet(viewsets.ModelViewSet):

    queryset = GameSession.objects.all()
    serializer_class = GameSessionSerializer

    @action(detail=False, methods=['post'], url_path='start')
    def start_game(self, request):

        serializer = StartGameSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        # Create player and session
        session = serializer.save()

        # Return complete session data
        response_serializer = GameSessionSerializer(session)

        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED
        )

    def list(self, request):

        sessions = self.get_queryset()
        serializer = self.get_serializer(sessions, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):

        session = self.get_object()
        serializer = self.get_serializer(session)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'], url_path='complete')
    def complete_game(self, request, pk=None):

        session = self.get_object()

        # Check if already completed
        if session.completed:
            return Response(
                {
                    "error": "This game session has already been completed.",
                    "session_id": session.id,
                    "completed_at": session.updated_at
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Validate incoming data
        serializer = CompleteGameSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        # Update the session
        updated_session = serializer.update(session, serializer.validated_data)

        # Return updated session data
        response_serializer = GameSessionSerializer(updated_session)

        return Response(
            response_serializer.data,
            status=status.HTTP_200_OK
        )

    def list(self, request):
        sessions = self.get_queryset()
        serializer = self.get_serializer(sessions, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        session = self.get_object()
        serializer = self.get_serializer(session)
        return Response(serializer.data)