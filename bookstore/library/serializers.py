from rest_framework import serializers
from .models import Book, Publisher


class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ['id', 'name', 'country']


class BookSerializer(serializers.ModelSerializer):
    publisher_detail = PublisherSerializer(source='publisher', read_only=True)
    
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'published_date', 'publisher', 'publisher_detail']
        read_only_fields = ['id']
    
    def validate_title(self, value):
        """Валидация названия книги"""
        if len(value) < 3:
            raise serializers.ValidationError("Название книги должно содержать минимум 3 символа")
        return value
    
    def validate_author(self, value):
        """Валидация имени автора"""
        if len(value) < 2:
            raise serializers.ValidationError("Имя автора должно содержать минимум 2 символа")
        return value
    
    def validate_published_date(self, value):
        """Валидация даты публикации"""
        from datetime import date
        if value > date.today():
            raise serializers.ValidationError("Дата публикации не может быть в будущем")
        return value