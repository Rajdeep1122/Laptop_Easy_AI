from django.db import models


class Laptop(models.Model):

    title = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField()
    condition = models.CharField(max_length=50)
    image = models.ImageField(upload_to='laptops/')
    approved = models.BooleanField(default=False)
    seller_email = models.EmailField()
    sold = models.BooleanField(
    default=False
)

    def __str__(self):
        return self.title