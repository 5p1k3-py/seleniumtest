from django.db import models
from django.utils import timezone

class Product(models.Model):
    full_name = models.CharField(max_length=500, null=True, blank=True)
    brand = models.CharField(max_length=255, null=True, blank=True)
    product_code = models.CharField(max_length=100, null=True, blank=True, unique=True)
    articul = models.CharField(max_length=100, null=True, blank=True)
    link = models.URLField(max_length=1000, null=True, blank=True)
    price_regular = models.CharField(max_length=50, null=True, blank=True)
    color = models.CharField(max_length=100, null=True, blank=True)
    memory = models.CharField(max_length=100, null=True, blank=True)
    images = models.JSONField(default=list, blank=True)
    specifications = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(default=timezone.now, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name if self.full_name else "Unnamed Product"