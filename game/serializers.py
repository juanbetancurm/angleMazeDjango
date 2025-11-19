from rest_framework import serializers
from .models import Maze, Player, GameSession


class MazeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Maze
        fields = '__all__'

        read_only_fields = ['id', 'created_at', 'updated_at']


class PlayerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Player
        fields = ['id', 'name', 'course', 'created_at']
        read_only_fields = ['id', 'created_at']


class GameSessionSerializer(serializers.ModelSerializer):

    player = PlayerSerializer(read_only=True)
    maze = MazeSerializer(read_only=True)

    class Meta:
        model = GameSession
        fields = [
            'id',
            'player',
            'maze',
            'completed',
            'score',
            'commands_used',
            'completion_time',
            'command_history',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class StartGameSerializer(serializers.Serializer):

    player_name = serializers.CharField(
        max_length=100,
        required=True,
        help_text="Player's name"
    )

    course = serializers.CharField(
        max_length=20,
        required=True,
        help_text="Course or class (8A, 8B, or 8C)"
    )

    maze_id = serializers.IntegerField(
        required=True,
        help_text="ID of the maze to play"
    )

    def validate_maze_id(self, value):
        try:
            Maze.objects.get(id=value)
        except Maze.DoesNotExist:
            raise serializers.ValidationError(
                f"Maze with ID {value} does not exist."
            )
        return value

    def create(self, validated_data):
        # Get or create player
        player, created = Player.objects.get_or_create(
            name=validated_data['player_name'],
            course=validated_data['course']
        )

        # Get maze
        maze = Maze.objects.get(id=validated_data['maze_id'])

        # Create session
        session = GameSession.objects.create(
            player=player,
            maze=maze
        )

        return session

class CompleteGameSerializer(serializers.Serializer):

        completed = serializers.BooleanField(
            required=True,
            help_text="Was the game completed successfully"
        )

        score = serializers.IntegerField(
            required=False,
            allow_null=True,
            help_text="Final score"
        )

        commands_used = serializers.IntegerField(
            required=True,
            min_value=0,
            help_text="Number of commands used to finish the game"
        )

        completion_time = serializers.FloatField(
            required=True,
            min_value=0.0,
            help_text="Time taken to complete the game"
        )

        command_history = serializers.JSONField(
            required=False,
            allow_null=True,
            help_text="Commands executed during the game"
        )

        def validate_score(self, value):

            if value is not None and (value < 0 or value > 1000):
                raise serializers.ValidationError(
                    "Score must be between 0 and 1000."
                )
            return value

        def validate_command_history(self, value):

            if value is not None and not isinstance(value, list):
                raise serializers.ValidationError(
                    "Command history must be an array."
                )
            return value

        def update(self, instance, validated_data):
            # Update basic fields
            instance.completed = validated_data.get('completed', instance.completed)
            instance.commands_used = validated_data.get('commands_used', instance.commands_used)
            instance.completion_time = validated_data.get('completion_time', instance.completion_time)

            # Update command history if provided
            command_history = validated_data.get('command_history')
            if command_history is not None:
                instance.command_history = command_history

            # Calculate score if not provided
            score = validated_data.get('score')
            if score is not None:
                instance.score = score
            else:
                # Auto-calculate score based on commands used
                instance.score = instance.calculate_score()

            instance.save()
            return instance