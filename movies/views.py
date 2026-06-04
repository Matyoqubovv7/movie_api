from rest_framework import generics, filters
from django.shortcuts import get_object_or_404
from .models import Category, Movie
from .serializers import CategorySerializer, MovieSerializer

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
