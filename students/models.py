from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    # Qo‘shimcha ma'lumotlar

    def __str__(self):
        return self.user.username

class Student(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    jdu_id = models.CharField(max_length=20, unique=True)
    group = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.full_name} ({self.jdu_id})"
