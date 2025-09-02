
from django.db import models


class Library(models.Model):
    title = models.CharField(max_length=155, verbose_name='Заголовка')
    description = models.TextField(verbose_name='Описание')
    image = models.ImageField(upload_to='librare', verbose_name='Фото')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Библиотека'
        verbose_name_plural = 'Библиотеки'


class Author(models.Model):
    name = models.CharField(max_length=155)
    birth_year = models.CharField(max_length=4, verbose_name="Год рождения")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = "Авторы"


class Book(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(default="No description")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    available_copies = models.PositiveIntegerField(default=1, verbose_name="Доступные копии")

    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Обновлено')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['-created_at']


class Reader(models.Model):
    user = models.CharField(max_length=155, verbose_name='Пользователь')

    def __str__(self):
        return self.user


class Borrowing(models.Model):
    reader = models.ForeignKey(Reader, on_delete=models.CASCADE, verbose_name="Читатель")
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrowed_at = models.DateTimeField(verbose_name='Дата выдачи', auto_now_add=True)
    return_date = models.DateTimeField(verbose_name='Дата возврата')
    returned = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.pk:  # новая запись
            if self.book.available_copies <= 0:
                raise ValueError("Нет доступных копий книги!")
            self.book.available_copies -= 1
            self.book.save()
        super().save(*args, **kwargs)

    def mark_as_returned(self):
        if not self.returned:
            self.returned = True
            self.book.available_copies += 1
            self.book.save()
            super().save()

    def __str__(self):
        return f"{self.reader} - {self.book}"
