from django.urls import path
from .views import (
    CategoryListView,
    MovieListView,
    MovieDetailView,
    CategoryMoviesView,
    RandomMovieView,
    TopRatedMoviesView,
    LatestMoviesView,
    TrendingMoviesView
)

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('films/', MovieListView.as_view(), name='movie-list'),
    path('films/<int:id>/', MovieDetailView.as_view(), name='movie-detail'),
    path('category/<slug:slug>/', CategoryMoviesView.as_view(), name='category-movies'),
    path('search/', MovieListView.as_view(), name='movie-search'), # uses search filter
    path('random/', RandomMovieView.as_view(), name='movie-random'),
    path('top-rated/', TopRatedMoviesView.as_view(), name='movie-top-rated'),
    path('latest/', LatestMoviesView.as_view(), name='movie-latest'),
    path('trending/', TrendingMoviesView.as_view(), name='movie-trending'),
]
