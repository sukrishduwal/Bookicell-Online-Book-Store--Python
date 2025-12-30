from django.db import models
from django.utils.text import slugify
# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=100)
    slug=models.SlugField(max_length=100, unique=True, blank=True)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.category_name) 
        super(Category, self).save(*args, **kwargs)

    def __str__(self):
        return self.category_name

class Product(models.Model):
    product_name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='static/products/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    Author_name = models.CharField(max_length=100)
    stock = models.IntegerField(default=10)
    description = models.TextField()
    quantity_type=models.ForeignKey('Quantity', on_delete=models.PROTECT, null=True, blank=True)
    language_type=models.ForeignKey('LanguageVarient', on_delete=models.PROTECT, null=True, blank=True)
    slug=models.SlugField(max_length=200, unique=True, blank=True)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.product_name) 
        super(Product, self).save(*args, **kwargs)
    def __str__(self):
        return self.product_name
    
class Quantity(models.Model):
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return self.quantity
class LanguageVarient(models.Model):
    language = models.CharField(max_length=50)

    def __str__(self):
        return self.language
class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    image = models.ImageField(upload_to='static/products/')

    def __str__(self):
        return f"Image for {self.product.product_name}"