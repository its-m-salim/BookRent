from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import CustomUserManager

class User(AbstractUser):

    email = models.CharField(max_length=50, unique=True)
    
    objects = CustomUserManager()
    
    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []
    
    