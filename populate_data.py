#!/usr/bin/env python
"""
Data population script for The Electric Dreamers band website.
Run this script to add sample data to the database.
"""

import os
import sys
import django
from datetime import datetime, timedelta
from decimal import Decimal

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'BandWebsite.settings')
django.setup()

from band.models import Album, TourDate, News
from django.contrib.auth.models import User

def create_sample_data():
    """Create sample data for the band website."""
    
    print("Creating sample data for The Electric Dreamers...")
    
    # Get or create admin user
    admin_user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@example.com',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
        print("Created admin user: admin (password: admin123)")
    
    # Create sample albums
    albums_data = [
        {
            'title': 'Electric Dreams',
            'release_date': datetime(2023, 6, 15).date(),
            'description': 'Our debut album that explores the boundaries between reality and dreams. Features our signature progressive rock sound with electronic elements.',
            'genre': 'Progressive Rock',
            'track_count': 12,
            'duration': '58:32'
        },
        {
            'title': 'Neon Nights',
            'release_date': datetime(2024, 3, 22).date(),
            'description': 'A journey through the neon-lit streets of the future. This album pushes our sound into new territories with synth-rock fusion.',
            'genre': 'Synth Rock',
            'track_count': 10,
            'duration': '52:18'
        },
        {
            'title': 'Cosmic Echoes',
            'release_date': datetime(2022, 11, 8).date(),
            'description': 'An experimental EP that explores space-themed concepts through ambient rock and electronic soundscapes.',
            'genre': 'Ambient Rock',
            'track_count': 6,
            'duration': '28:45'
        }
    ]
    
    for album_data in albums_data:
        album, created = Album.objects.get_or_create(
            title=album_data['title'],
            defaults=album_data
        )
        if created:
            print(f"Created album: {album.title}")
    
    # Create sample tour dates
    upcoming_date = datetime.now() + timedelta(days=30)
    tour_dates_data = [
        {
            'venue': 'The Grand Hall',
            'city': 'New York',
            'country': 'USA',
            'date': upcoming_date + timedelta(days=7),
            'ticket_price': Decimal('45.00'),
            'is_sold_out': False,
            'description': 'Our biggest show yet! Join us for an unforgettable night of progressive rock magic.'
        },
        {
            'venue': 'Royal Albert Hall',
            'city': 'London',
            'country': 'UK',
            'date': upcoming_date + timedelta(days=21),
            'ticket_price': Decimal('55.00'),
            'is_sold_out': False,
            'description': 'Historic venue, epic performance. Don\'t miss this special show in the heart of London.'
        },
        {
            'venue': 'Olympia Theatre',
            'city': 'Paris',
            'country': 'France',
            'date': upcoming_date + timedelta(days=35),
            'ticket_price': Decimal('50.00'),
            'is_sold_out': True,
            'description': 'SOLD OUT! Our first show in Paris promises to be legendary.'
        },
        {
            'venue': 'The Fillmore',
            'city': 'San Francisco',
            'country': 'USA',
            'date': datetime.now() - timedelta(days=15),
            'ticket_price': Decimal('40.00'),
            'is_sold_out': False,
            'description': 'Past show - What an incredible night it was!'
        },
        {
            'venue': 'Metro Theatre',
            'city': 'Sydney',
            'country': 'Australia',
            'date': datetime.now() - timedelta(days=45),
            'ticket_price': Decimal('65.00'),
            'is_sold_out': False,
            'description': 'Past show - Our first international tour was amazing!'
        }
    ]
    
    for tour_data in tour_dates_data:
        tour_date, created = TourDate.objects.get_or_create(
            venue=tour_data['venue'],
            city=tour_data['city'],
            date=tour_data['date'],
            defaults=tour_data
        )
        if created:
            print(f"Created tour date: {tour_date.venue} - {tour_date.city}")
    
    # Create sample news
    news_data = [
        {
            'title': 'New Album "Neon Nights" Released!',
            'content': 'We are thrilled to announce the release of our latest album "Neon Nights"! This album represents a new direction for our sound, blending our signature progressive rock with modern electronic elements. The response from fans has been incredible, and we can\'t wait to perform these new songs live on our upcoming tour.',
            'published_date': datetime.now() - timedelta(days=5)
        },
        {
            'title': 'World Tour Announced for 2024',
            'content': 'Get ready for the most ambitious tour we\'ve ever planned! Starting this summer, we\'ll be visiting over 20 cities across North America, Europe, and Asia. This tour will feature our complete discography, including songs from our latest album "Neon Nights". Tickets go on sale next week - don\'t miss out!',
            'published_date': datetime.now() - timedelta(days=12)
        },
        {
            'title': 'Behind the Scenes: Recording "Neon Nights"',
            'content': 'Ever wondered how we create our unique sound? In this exclusive behind-the-scenes look, we take you through the recording process of "Neon Nights". From the initial songwriting sessions to the final mixing, discover how we blend traditional rock instruments with cutting-edge electronic production techniques.',
            'published_date': datetime.now() - timedelta(days=20)
        }
    ]
    
    for news_data_item in news_data:
        news, created = News.objects.get_or_create(
            title=news_data_item['title'],
            defaults={
                'content': news_data_item['content'],
                'published_date': news_data_item['published_date'],
                'author': admin_user
            }
        )
        if created:
            print(f"Created news: {news.title}")
    
    print("\nSample data creation completed!")
    print("\nYou can now:")
    print("1. Run 'python manage.py runserver' to start the website")
    print("2. Visit http://127.0.0.1:8000/ to see the website")
    print("3. Visit http://127.0.0.1:8000/admin/ to access the admin panel")
    print("   - Username: admin")
    print("   - Password: admin123")

if __name__ == '__main__':
    create_sample_data()
