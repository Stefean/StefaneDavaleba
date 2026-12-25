from django.urls import path

from . import views

urlpatterns = [
    path("songs/", views.song_list_create, name="song-list-create"),
    path("songs/<slug:slug>/", views.song_detail, name="song-detail"),
    path("artists/", views.artist_list_create, name="artist-list-create"),
    path("artists/<int:pk>/songs/", views.artist_songs, name="artist-songs"),
]