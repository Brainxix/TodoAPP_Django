from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Tasks(models.Model):
        user = models.ForeignKey(
            User,
            on_delete=models.CASCADE,
            related_name="tasks"
        )
     

        title = models.CharField(max_length=200)
        description = models.TextField(blank=True)
        completed = models.BooleanField(default=False)
        created_at = models.DateTimeField(auto_now_add=True)
    
        
        def __str__(self):
            return self.title
    
class Profile(models.Model):
    user= models.OneToOneField(User, on_delete= models.CASCADE,)
    bio = models.TextField(blank=True)
    
    image = models.ImageField(
        upload_to="profile_pictures/",
        default="profile_pictures/default.png",
        blank=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
    
@receiver(post_save,sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
        
@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
    
    


# from django.db import models

# # Create your models here.
# class Tour(models.Model):
#     origin_country = models.CharField(max_length = 100)
#     destination_country = models.CharField(max_length= 64)
#     number_of_nights = models.IntegerField()
#     price = models.IntegerField()
    
#     # this is a str representation of the tours
#     def __str__(self):
#         return f"From {self.origin_country} to {self.destination_country} for {self.number_of_nights} nights at ${self.price}"