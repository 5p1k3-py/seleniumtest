from django.db import models

class Product(models.Model):
    full_name = models.CharField(max_length=500)
    product_code = models.CharField(max_length=100, unique=True)
    color = models.CharField(max_length=100, blank=True, null=True)
    memory = models.CharField(max_length=100, blank=True, null=True)
    brand = models.CharField(max_length=100, blank=True, null=True)
    price_regular = models.DecimalField(max_digits=10, decimal_places=2, null=True)
    price_promo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    reviews_count = models.CharField(max_length=50, default="0")
    screen_diagonal = models.CharField(max_length=100, blank=True)
    screen_resolution = models.CharField(max_length=100, blank=True)
    # Если вы сохраняете список картинок и словарь характеристик:
    images = models.JSONField(default=list)
    specifications = models.JSONField(default=dict)