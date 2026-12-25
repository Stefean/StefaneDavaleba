from django.db import models


class Artist(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=50)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Song(models.Model):
    class Genre(models.TextChoices):
        POP = "pop", "პოპი"
        ROCK = "rock", "როკი"
        FOLK = "folk", "ფოლკი"
        HIPHOP = "hiphop", "ჰიპ-ჰოპი"
        ELECTRONIC = "electronic", "ელექტრონული"
        KIDS = "kids", "საბავშვო"

    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="songs")
    genre = models.CharField(max_length=20, choices=Genre.choices)
    duration_seconds = models.PositiveIntegerField()
    plays = models.PositiveIntegerField(default=0)
    release_year = models.PositiveIntegerField()
    is_explicit = models.BooleanField(default=False)

    class Meta:
        ordering = ["-plays"]

    def __str__(self):
        return self.title
