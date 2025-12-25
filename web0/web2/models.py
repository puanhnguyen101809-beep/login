from django.db import models
from django.contrib.auth.models import AbstractUser
class CustomUser(AbstractUser):
    suusername = models.CharField(max_length=63)
    supassword = models.CharField(max_length=63)
    



# Create your models here.
