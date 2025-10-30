"""Django app configuration for the band application."""

from django.apps import AppConfig


class BandConfig(AppConfig):
    """App configuration for the `band` Django app."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'band'
