from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.db import models
#from .views import User

# Create your models here.

class User(AbstractUser):
    pass


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.user.email


class Classroom(models.Model):
    name = models.CharField(max_length= 50)
    teacher = models.CharField(max_length= 50)

    def __str__(self):
        return self.name

class Student(models.Model):
    name = models.CharField(max_length= 100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    classroom = models.ForeignKey(Classroom, on_delete=models.SET_NULL, null=True, blank=True)
    custom_classroom = models.CharField(
        max_length=100,
        blank=True,
        help_text="Enter classroom if not in list"
    )

    def save(self, *args, **kwargs):
        if not self.classroom and self.custom_classroom:
            classroom, _ = Classroom.objects.get_or_create(
                name=self.custom_classroom
            )
            self.classroom = classroom
        super().save(*args, **kwargs)
   

   
    
    class meta:
        permissions = [
            ('can_promote_student', 'can promote student'),
        ]

def __str__(self):
    return f"{self.name} - {self.section}"
