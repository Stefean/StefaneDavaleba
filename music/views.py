from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Artist, Song
from .serializers import ArtistSerializer, SongListSerializer, SongSerializer


@api_view(["GET", "POST"])
def song_list_create(request):
    if request.method == "GET":
        songs = Song.objects.select_related("artist").all()
        genre = request.query_params.get("genre")
        if genre:
            songs = songs.filter(genre=genre)
        serializer = SongListSerializer(songs, many=True)
        return Response(serializer.data)

    serializer = SongSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def song_detail(request, slug):
    song = get_object_or_404(Song.objects.select_related("artist"), slug=slug)
    serializer = SongSerializer(song)
    return Response(serializer.data)


@api_view(["GET", "POST"])
def artist_list_create(request):
    if request.method == "GET":
        artists = Artist.objects.all()
        serializer = ArtistSerializer(artists, many=True)
        return Response(serializer.data)

    serializer = ArtistSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def artist_songs(request, pk):
    artist = get_object_or_404(Artist, pk=pk)
    songs = artist.songs.select_related("artist").all()
    serializer = SongListSerializer(songs, many=True)
    return Response(
        {
            "artist": artist.name,
            "count": songs.count(),
            "songs": serializer.data,
        }
    )