from django.db import models

class Movie(models.Model):
    movie = models.CharField(max_length=100)
    release_year = models.CharField(max_length=4)

   
