"""Admin registrations for managing band content in Django admin."""

from django.contrib import admin
from .models import Album, TourDate, News

@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    """Admin configuration for `Album` items."""
    list_display = ('title', 'release_date', 'genre', 'track_count', 'duration')
    list_filter = ('genre', 'release_date')
    search_fields = ('title', 'description')
    date_hierarchy = 'release_date'

@admin.register(TourDate)
class TourDateAdmin(admin.ModelAdmin):
    """Admin configuration for `TourDate` records."""
    list_display = ('venue', 'city', 'country', 'date', 'ticket_price', 'is_sold_out')
    list_filter = ('country', 'is_sold_out', 'date')
    search_fields = ('venue', 'city', 'country')
    date_hierarchy = 'date'

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    """Admin configuration for `News` articles."""
    list_display = ('title', 'author', 'published_date')
    list_filter = ('published_date', 'author')
    search_fields = ('title', 'content')
    date_hierarchy = 'published_date'
