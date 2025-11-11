from django.contrib import admin
from .models import Movie, Performance

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'genre', 'release_year', 'duration']
    list_filter = ['genre', 'release_year']
    search_fields = ['title']

@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ['movie', 'datetime', 'price', 'hall', 'available_seats']
    list_filter = ['datetime', 'hall']
    date_hierarchy = 'datetime'