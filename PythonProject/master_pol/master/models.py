from django.db import models

class Region(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class City(models.Model):
    name = models.CharField(max_length=100)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)

class Street(models.Model):
    name = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE)

class Address(models.Model):
    street = models.ForeignKey(Street, on_delete=models.CASCADE)
    number_home = models.IntegerField()

class ProductType(models.Model):  # Исправлено
    name = models.CharField(max_length=100)
    product_type_ratio = models.FloatField()

class Product(models.Model):
    name = models.CharField(max_length=100)
    type = models.ForeignKey(ProductType, on_delete=models.CASCADE)
    artikul = models.CharField(max_length=50)
    partner_min_ratio = models.FloatField()

class PartnerType(models.Model):  # Исправлено
    name = models.CharField(max_length=100)

class Partner(models.Model):
    name = models.CharField(max_length=100)
    type = models.ForeignKey(PartnerType, on_delete=models.CASCADE)  # Исправлено
    CEO = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=100)
    address = models.ForeignKey(Address, on_delete=models.CASCADE)
    INU = models.CharField(max_length=100)
    reiting = models.IntegerField()

class PartnerProduct(models.Model):  # Исправлено
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.CharField(max_length=100)
    data = models.CharField(max_length=100)