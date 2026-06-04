from rest_framework import generics, filters
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import Category, Movie
from .serializers import CategorySerializer, MovieSerializer
import random

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = None

class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'director']
    ordering_fields = ['year', 'rating', 'title']

class MovieDetailView(generics.RetrieveAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    lookup_field = 'id'

class CategoryMoviesView(generics.ListAPIView):
    serializer_class = MovieSerializer

    def get_queryset(self):
        slug = self.kwargs['slug']
        get_object_or_404(Category, slug=slug)
        return Movie.objects.filter(category__slug=slug)

class RandomMovieView(APIView):
    def get(self, request):
        movies = list(Movie.objects.values_list('id', flat=True))
        if not movies:
            return Response({"detail": "No movies available."}, status=404)
        random_id = random.choice(movies)
        movie = Movie.objects.get(id=random_id)
        serializer = MovieSerializer(movie)
        return Response(serializer.data)

class TopRatedMoviesView(generics.ListAPIView):
    queryset = Movie.objects.order_by('-rating')[:10]
    serializer_class = MovieSerializer
    pagination_class = None

class LatestMoviesView(generics.ListAPIView):
    queryset = Movie.objects.order_by('-year', '-id')[:10]
    serializer_class = MovieSerializer
    pagination_class = None

class TrendingMoviesView(generics.ListAPIView):
    # Simulated trending: highly rated and recent
    queryset = Movie.objects.filter(rating__gte=8.0).order_by('-year')[:10]
    serializer_class = MovieSerializer
    pagination_class = None
