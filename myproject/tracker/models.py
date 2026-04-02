from django.db import models

class Transaction(models.Model):
    text=models.CharField(max_length=100)
    amount=models.FloatField()
    def __str__(self):
        return self.text

# Create your models here.
