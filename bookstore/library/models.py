from django.db import models
class Publisher(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название издательства")
    country = models.CharField(max_length=50, verbose_name="Страна")
    
    class Meta:
        verbose_name = "Издательство"
        verbose_name_plural = "Издательства"
    
    def __str__(self):
        return self.name
    
class Book(models.Model):
    title = models.CharField(max_length=100, verbose_name="Название книги")
    author = models.CharField(max_length=50, verbose_name="Автор")
    published_date = models.DateField(verbose_name="Дата публикации")
    publisher = models.ForeignKey(
        Publisher, 
        on_delete=models.CASCADE, 
        related_name='books',
        verbose_name="Издательство",
        null=True,
        blank=True
    )
    
    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title

# Create your models here.
