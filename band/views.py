"""Public-facing views for the band website.

Provides pages for home, discography, tour dates, auth, and profiles.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.utils import timezone
from .models import Album, TourDate, News

# Create your views here.

def home(request):
    """Home page view with band introduction and latest news"""
    latest_news = News.objects.all()[:3]  # Get latest 3 news items
    context = {
        'latest_news': latest_news,
    }
    return render(request, 'band/home.html', context)

def discography(request):
    """Discography page showing all albums"""
    albums = Album.objects.all()
    
    # Calculate statistics
    total_albums = albums.count()
    total_tracks = sum(album.track_count for album in albums) if albums else 0
    
    # Calculate total duration (convert MM:SS to seconds, sum, then convert back)
    total_duration_seconds = 0
    if albums:
        for album in albums:
            if album.duration:
                try:
                    # Parse duration in format "MM:SS" or "HH:MM:SS"
                    parts = album.duration.split(':')
                    if len(parts) == 2:  # MM:SS
                        minutes, seconds = map(int, parts)
                        total_duration_seconds += minutes * 60 + seconds
                    elif len(parts) == 3:  # HH:MM:SS
                        hours, minutes, seconds = map(int, parts)
                        total_duration_seconds += hours * 3600 + minutes * 60 + seconds
                except (ValueError, AttributeError):
                    continue
    
    # Convert total seconds back to HH:MM:SS format
    if total_duration_seconds > 0:
        hours = total_duration_seconds // 3600
        minutes = (total_duration_seconds % 3600) // 60
        seconds = total_duration_seconds % 60
        if hours > 0:
            total_duration = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        else:
            total_duration = f"{minutes:02d}:{seconds:02d}"
    else:
        total_duration = "0:00"
    
    # Calculate years active
    if albums:
        earliest_year = min(album.release_date.year for album in albums)
        current_year = timezone.now().year
        years_active = current_year - earliest_year + 1
    else:
        years_active = 2024
    
    context = {
        'albums': albums,
        'total_albums': total_albums,
        'total_tracks': total_tracks,
        'total_duration': total_duration,
        'years_active': years_active,
    }
    return render(request, 'band/discography.html', context)

def tour_dates(request):
    """Tour dates page showing upcoming shows"""
    upcoming_shows = TourDate.objects.filter(date__gte=timezone.now())
    past_shows = TourDate.objects.filter(date__lt=timezone.now())
    context = {
        'upcoming_shows': upcoming_shows,
        'past_shows': past_shows,
    }
    return render(request, 'band/tour_dates.html', context)

def user_login(request):
    """User login view"""
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('band:home')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'band/login.html')

def user_logout(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('band:home')

def user_register(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to the band!')
            return redirect('band:home')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserCreationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'band/register.html', context)

@login_required
def profile(request):
    """User profile view (requires login)"""
    return render(request, 'band/profile.html')
