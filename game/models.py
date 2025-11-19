from django.db import models

# Create your models here.
class Maze(models.Model):

    #Difficulty Selection
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    #Data to catch
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text='The name of the maze',
    )

    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default='easy',
        help_text='The difficulty of the maze',
    )

    maze_data = models.JSONField(
        help_text='Complete maze configuration (walls, enemies, paths, etc.)',
    )

    #Date record
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'mazes'
        ordering = ['difficulty', 'name']
        verbose_name = 'Maze'
        verbose_name_plural = 'Mazes'

    def __str__(self):
        #For logs
        return f"{self.name} ({self.get_difficulty_display()})"


    #Player Model

class Player(models.Model):

    name = models.CharField(
        max_length=100,
        help_text="Player's name"
    )

    course = models.CharField(
        max_length=20,
        help_text="Course or class (8A, 8B, or 8C)"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'players'
        unique_together = [['name', 'course']]
        ordering = ['course', 'name']
        verbose_name = 'Player'
        verbose_name_plural = 'Players'
        indexes = [
            models.Index(fields=['course']),
            models.Index(fields=['name']),
        ]

    def __str__(self):
        return f"{self.name} ({self.course})"

class GameSession(models.Model):
    player = models.ForeignKey(
        Player,
        on_delete=models.CASCADE,
        related_name='sessions',
        help_text='The player who made this session'
    )

    maze = models.ForeignKey(
        Maze,
        on_delete=models.CASCADE,
        related_name='sessions',
        help_text='Maze being played'
    )

    completed = models.BooleanField(
        default=False,
        help_text='Whether the game session was completed'
    )

    score = models.IntegerField(
        default=0,
        help_text='Final score (0-1000)'
    )

    commands_used = models.IntegerField(
        default=0,
        help_text='Number of commands executed'
    )

    completion_time = models.FloatField(
        default=0,
        help_text='Time taken to complete the maze (seconds)'
    )
    command_history = models.JSONField(
        default=list,
        blank=True,
        help_text='A list of commands executed'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='The time the maze was created'
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='The time the maze was updated'
    )

    class Meta:
        db_table = 'game_sessions'
        ordering = ['-created_at']
        verbose_name = 'Game Session'
        verbose_name_plural = 'Game Sessions'

        indexes = [
            models.Index(fields=['player', 'maze']),
            models.Index(fields=['completed']),
            models.Index(fields=['-score']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        status = "Completed" if self.completed else "In Progress"
        return f"{self.player.name} - {self.maze.name} ({status})"

    def calculate_score(self):
        if self.completed:
            # Base 1000, 10 points per command
            base_score = 1000
            penalty = self.commands_used * 10
            self.score = max(base_score - penalty, 0)
            return self.score
        return 0





























