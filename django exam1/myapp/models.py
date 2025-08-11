from django.db import models

# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=100)
    quanttity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    photo = models.ImageField(upload_to='photo/', blank=True)
    video = models.FileField(upload_to='video/', blank=True)

    def __str__(self):
        return self.title



