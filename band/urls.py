from django.urls import path
from . import views

app_name = 'band'

urlpatterns = [
    path('', views.home, name='home'),
    path('discography/', views.discography, name='discography'),
    path('tour-dates/', views.tour_dates, name='tour_dates'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.user_register, name='register'),
    path('profile/', views.profile, name='profile'),
]
