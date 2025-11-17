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