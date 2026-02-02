from django.db import models

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    weight = models.FloatField()
    bio = models.TextField()
    gym= models.CharField(max_length=100)

    friends = models.ManyToManyField("self", symmetrical=True, blank=True)

    def __str__(self):
        return self.name





class Exercise(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)


    type = models.CharField(max_length=20)
    weight =models.FloatField()
    reps= models.IntegerField()
    sets=models.IntegerField()

    def __str__(self):
        return f"{self.type} - {self.profile.name}"

class Friendship(models.Model):
    from_profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="friendships_sent")
    to_profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="friendships_received")

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("accepted", "Accepted"),
        ("blocked", "Blocked"),
    ]

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.from_profile} → {self.to_profile} ({self.status})"

  


    
