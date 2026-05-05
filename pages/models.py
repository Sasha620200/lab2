from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва")
    slug = models.SlugField(max_length=120, unique=True, verbose_name="Slug")
    description = models.TextField(blank=True, verbose_name="Опис")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено о")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено о")

    class Meta:
        verbose_name = "Категорія"
        verbose_name_plural = "Категорії"

    def __str__(self):
        return self.name


class Team(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва")
    slug = models.SlugField(max_length=120, unique=True, verbose_name="Slug")
    country = models.CharField(max_length=100, verbose_name="Країна")
    base = models.CharField(max_length=150, verbose_name="База команди")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено о")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено о")

    class Meta:
        verbose_name = "Команда"
        verbose_name_plural = "Команди"

    def __str__(self):
        return self.name


class Driver(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ім'я")
    slug = models.SlugField(max_length=120, unique=True, verbose_name="Slug")
    number = models.PositiveIntegerField(verbose_name="Номер пілота")
    country = models.CharField(max_length=100, verbose_name="Країна")
    points = models.PositiveIntegerField(default=0, verbose_name="Очки")
    team = models.ForeignKey(
        Team,
        on_delete=models.CASCADE,
        related_name="drivers",
        verbose_name="Команда"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено о")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено о")

    class Meta:
        verbose_name = "Пілот"
        verbose_name_plural = "Пілоти"

    def __str__(self):
        return self.name