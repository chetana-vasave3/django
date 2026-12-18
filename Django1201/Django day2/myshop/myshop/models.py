from django.db import models
#db is a mdule to create databases
#in db we have radymade class models which we can use to create our own database tables
class Product(models.Model):
    username=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=100)
    