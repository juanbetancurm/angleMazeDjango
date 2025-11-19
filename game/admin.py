from django.contrib import admin
from .models import Maze, Player, GameSession


# Register your models here.
@admin.register(Maze)
class MazeAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'difficulty', 'created_at']
    list_filter = ['difficulty', 'created_at']
    search_fields = ['name']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['difficulty', 'name']


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):

    list_display = ['id', 'name', 'course', 'created_at', 'total_games']
    list_filter = ['course', 'created_at']
    search_fields = ['name', 'course']
    readonly_fields = ['created_at']
    ordering = ['course', 'name']

    def total_games(self, obj):
        return obj.sessions.count()

    total_games.short_description = 'Games Played'


@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'player',
        'maze',
        'completed',
        'score',
        'commands_used',
        'created_at'
    ]

    list_filter = [
        'completed',
        'maze__difficulty',
        'created_at'
    ]

    search_fields = [
        'player__name',
        'player__course',
        'maze__name'
    ]

    readonly_fields = ['created_at', 'updated_at']

    ordering = ['-created_at']  # Most recent first

    # Group fields in the form
    fieldsets = (
        ('Game Information', {
            'fields': ('player', 'maze')
        }),
        ('Results', {
            'fields': ('completed', 'score', 'commands_used', 'completion_time')
        }),
        ('Command History', {
            'fields': ('command_history',),
            'classes': ('collapse',)  # Collapsed by default
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )