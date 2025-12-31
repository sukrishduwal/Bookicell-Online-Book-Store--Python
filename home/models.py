from django.db import models
from django.utils.text import slugify
# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=100)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.category_name) 
        super(Category, self).save(*args, **kwargs)

    def __str__(self):
        return self.category_name



    
class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    address = models.TextField()

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    

    
class Product(models.Model):
    product_name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='static/products/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    Author_name = models.CharField(max_length=100)
    stock = models.IntegerField(default=10)
    description = models.TextField()
    language_type=models.ForeignKey('LanguageVarient', on_delete=models.PROTECT, null=True, blank=True)
    isbn=models.CharField(max_length=13, unique=True, null=True, blank=True)

    #add sale stuff
    is_on_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)


    def save(self, *args, **kwargs):
        self.slug = slugify(self.product_name) 
        super(Product, self).save(*args, **kwargs)
    def __str__(self):
        return self.product_name
    
class orders(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=False)
    address = models.TextField()
    phone_number = models.CharField(max_length=10)

    def __str__(self):
        return f"Order of {self.product.product_name} by {self.customer.first_name}"
    


class LanguageVarient(models.Model):
    language = models.CharField(max_length=50)

    def __str__(self):
        return self.language

