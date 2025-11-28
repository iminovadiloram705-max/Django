from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.core.cache import cache
from .models import Book, Publisher
from .serializers import BookSerializer


class BookListView(APIView):
    """
    GET /books/ — список всех книг
    POST /books/ — создание новой книги
    """
    
    def get(self, request):
        author = request.query_params.get('author', None)
        
        cache_key = f'books_list_{author}' if author else 'books_list_all'
        
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data, status=status.HTTP_200_OK)
        
        books = Book.objects.select_related('publisher').all()
        
        if author:
            books = books.filter(author__icontains=author)
        
        serializer = BookSerializer(books, many=True)
        
        cache.set(cache_key, serializer.data, 300)
        
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            cache.delete_pattern('books_list_*')
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class BookDetailView(APIView):
    """
    GET /books// — получить книгу
    PUT /books// — полное обновление книги
    PATCH /books// — частичное обновление книги
    DELETE /books// — удалить книгу
    """
    
    def get_object(self, pk):
        """Получить объект книги с оптимизацией"""
        cache_key = f'book_{pk}'
        cached_book = cache.get(cache_key)
        
        if cached_book:
            return cached_book
        
        book = get_object_or_404(Book.objects.select_related('publisher'), pk=pk)
        cache.set(cache_key, book, 300)
        return book
    
    def get(self, request, pk):
        book = self.get_object(pk)
        serializer = BookSerializer(book)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, pk):
        book = self.get_object(pk)
        serializer = BookSerializer(book, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            cache.delete(f'book_{pk}')
            cache.delete_pattern('books_list_*')
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BookDetailView(APIView):
    """
    GET /books// — получить книгу
    PUT /books// — полное обновление книги
    PATCH /books// — частичное обновление книги
    DELETE /books// — удалить книгу
    """
    def get_object(self, pk):
        """Получить объект книги с оптимизацией"""
        cache_key = f'book_{pk}'
        cached_book = cache.get(cache_key)
        
        if cached_book:
            return cached_book
        
        book = get_object_or_404(Book.objects.select_related('publisher'), pk=pk)
        cache.set(cache_key, book, 300)
        return book
    
    def get(self, request, pk):
        book = self.get_object(pk)
        serializer = BookSerializer(book)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, pk):
        book = self.get_object(pk)
        serializer = BookSerializer(book, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            cache.delete(f'book_{pk}')
            cache.delete_pattern('books_list_*')
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        book = self.get_object(pk)
        serializer = BookSerializer(book, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            cache.delete(f'book_{pk}')
            cache.delete_pattern('books_list_*')
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        book = self.get_object(pk)
        book.delete()
        cache.delete(f'book_{pk}')
        cache.delete_pattern('books_list_*')
        return Response(status=status.HTTP_204_NO_CONTENT)
