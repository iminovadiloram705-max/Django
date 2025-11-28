from django.contrib import admin
from .models import Book, Publisher

@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ['name', 'country']
    search_fields = ['name']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published_date', 'publisher']
    list_filter = ['published_date', 'publisher']
    search_fields = ['title', 'author']
    date_hierarchy = 'published_date'

# Register your models here.
