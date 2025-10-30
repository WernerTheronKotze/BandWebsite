"""Database models for the band website.

Defines core domain entities: albums, tour dates, and news posts.
"""

from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Album(models.Model):
    """Represents a music album released by the band."""
    title = models.CharField(max_length=200)
    release_date = models.DateField()
    cover_image = models.ImageField(upload_to='album_covers/', blank=True, null=True)
    description = models.TextField()
    genre = models.CharField(max_length=100)
    track_count = models.IntegerField()
    duration = models.CharField(max_length=20)  # e.g., "45:30"
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-release_date']

class TourDate(models.Model):
    """Represents a single tour performance date and venue details."""
    venue = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    date = models.DateTimeField()
    ticket_price = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    is_sold_out = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.venue} - {self.city}, {self.country} - {self.date.strftime('%B %d, %Y')}"
    
    class Meta:
        ordering = ['date']

class News(models.Model):
    """Represents a news article authored by a site user."""
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)
    published_date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-published_date']
        verbose_name_plural = 'News'
