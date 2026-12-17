from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    """Категория животных (собаки, кошки, птицы и т.д.)"""
    name = models.CharField("Название категории", max_length=100, unique=True)
    description = models.TextField("Описание", blank=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['name']


class Pet(models.Model):
    """Конкретное животное"""
    name = models.CharField("Кличка/Название", max_length=100)
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name='pets',
        verbose_name="Категория"
    )
    breed = models.CharField("Порода", max_length=100)
    age_months = models.IntegerField("Возраст (месяцев)")
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    description = models.TextField("Описание", blank=True)
    is_available = models.BooleanField("Доступен для продажи", default=True)
    created_at = models.DateTimeField("Дата добавления", auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.breed})"

    class Meta:
        verbose_name = "Животное"
        verbose_name_plural = "Животные"
        ordering = ['-created_at']


class Review(models.Model):
    """Отзыв покупателя"""
    pet = models.ForeignKey(
        Pet, 
        on_delete=models.CASCADE, 
        related_name='reviews',
        verbose_name="Животное"
    )
    author = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name="Автор отзыва"
    )
    rating = models.IntegerField("Оценка", choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField("Комментарий")
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    def __str__(self):
        return f"Отзыв на {self.pet.name} от {self.author.username}"

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ['-created_at']