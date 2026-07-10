from django.db import models

class Tasks(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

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