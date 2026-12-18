from django.db import models

# Create your models here.
class Payment(models.Model):
    customers_name=models.CharField(max_length=100)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    