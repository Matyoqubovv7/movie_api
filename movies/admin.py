from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Movie

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'year', 'director', 'rating', 'image_tag')
    list_filter = ('category', 'year', 'director')
    search_fields = ('title', 'director', 'description')
    ordering = ('-year', '-rating')
    
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="70" style="object-fit: cover;" />', obj.image)
        return "-"
    image_tag.short_description = 'Image'
