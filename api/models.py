from django.db import models

# Create your models here.
class Exercise(models.Model):
    type = models.CharField(max_length=20)
    weight =models.FloatField()
    reps= models.IntegerField()
    sets=models.IntegerField()

class Friend():
    name= models.CharField(max_length=50)
    age= models.IntegerField()
    gym = models.CharField(max_length=100)


    
