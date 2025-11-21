from django.db import models

# Create your models here.

# tasks/models.py

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название Категории")

    class Meta:
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name

class Task(models.Model):
    title = models.CharField(max_length=250, verbose_name="Название Задачи")
    description = models.TextField(verbose_name="Описание")
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name='tasks', 
        verbose_name="Категория"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name_plural = "Задачи"

    def __str__(self):
        return self.title