from rest_framework import serializers
from .models import Category, Movie

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description']

class MovieSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Movie
        fields = [
            'id', 'category', 'title', 'year', 'director', 'rating',
            'duration', 'description', 'image', 'trailer', 'country',
            'actors', 'genre'
        ]
