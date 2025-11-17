from django.contrib import admin
from .models import Maze


# Register your models here.
@admin.register(Maze)
class MazeAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'difficulty', 'created_at']
    list_filter = ['difficulty', 'created_at']
    search_fields = ['name']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['difficulty', 'name']