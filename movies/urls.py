from django.urls import path
from .views import (
    CategoryListView,
    MovieListView,
    MovieDetailView,
    CategoryMoviesView
)

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('films/', MovieListView.as_view(), name='movie-list'),
    path('films/<int:id>/', MovieDetailView.as_view(), name='movie-detail'),
    path('category/<slug:slug>/', CategoryMoviesView.as_view(), name='category-movies'),
]
