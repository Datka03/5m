from django.db import models
from apps.settings.models import Category


class Product(models.Model):
    title = models.CharField(max_length=155, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание товара')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products',
        blank=True,
        null=True
    )

    views = models.PositiveIntegerField(default=0, verbose_name='Просмотры')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/')
    sort = models.PositiveIntegerField(default=0, verbose_name='Сортировка')

    class Meta:
        verbose_name = 'Фото продукта'
        verbose_name_plural = 'Фото продуктов'
