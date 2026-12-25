from datetime import date

from rest_framework import serializers

from .models import Artist, Song


class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = ["id", "name", "country"]


class SongSerializer(serializers.ModelSerializer):
    class Meta:
        model = Song
        fields = [
            "id",
            "title",
            "slug",
            "artist",
            "genre",
            "duration_seconds",
            "plays",
            "release_year",
            "is_explicit",
        ]
        read_only_fields = ["plays"]

    def validate_release_year(self, value):
        current_year = date.today().year
        if value < 1900 or value > current_year:
            raise serializers.ValidationError(
                "წელი უნდა იყოს 1900-დან მიმდინარე წლამდე."
            )
        return value

    def validate_duration_seconds(self, value):
        if value < 30:
            raise serializers.ValidationError(
                "სიმღერა 30 წამზე მოკლე ვერ იქნება."
            )
        return value

    def validate(self, attrs):
        genre = attrs.get("genre", getattr(self.instance, "genre", None))
        is_explicit = attrs.get(
            "is_explicit", getattr(self.instance, "is_explicit", False)
        )
        if genre == Song.Genre.KIDS and is_explicit:
            raise serializers.ValidationError(
                "საბავშვო სიმღერა explicit ვერ იქნება."
            )
        return attrs


class SongListSerializer(serializers.ModelSerializer):
    artist_name = serializers.CharField(source="artist.name", read_only=True)
    duration = serializers.SerializerMethodField()

    class Meta:
        model = Song
        fields = ["id", "title", "slug", "artist_name", "genre", "duration", "plays"]

    def get_duration(self, obj):
        minutes, seconds = divmod(obj.duration_seconds, 60)
        return f"{minutes}:{seconds:02d}"