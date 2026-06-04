from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    category = models.ForeignKey(Category, related_name='movies', on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    year = models.IntegerField()
    director = models.CharField(max_length=255)
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    duration = models.CharField(max_length=50)
    description = models.TextField()
    image = models.URLField(max_length=500)
    trailer = models.URLField(max_length=500)
    country = models.CharField(max_length=100)
    actors = models.JSONField(default=list)
    genre = models.JSONField(default=list)

    def __str__(self):
        return self.title
