from django.db import models

# Create your models here.

class Staff(models.Model):
    staff_id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=50)
    password=models.CharField(max_length=6)

    class Meta:
        db_table="staff-table"
        
        
class Product(models.Model):
    product_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
   

    class Meta:
        db_table='product-table'