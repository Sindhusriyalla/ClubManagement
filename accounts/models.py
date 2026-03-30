from django.db import models
class Food(models.Model):
    food_name = models.CharField(max_length=100)
    cost = models.IntegerField()
    image = models.ImageField(upload_to='food_images/')

    def __str__(self):
        return self.food_name
# Create your models here.
