from django.db import models

# Create your models here.
class Student(models.Model):
    stu_id = models.IntegerField(primary_key=True)
    first_name = models.CharField(max_length=50,null=False)
    last_name = models.CharField(max_length=50,null=False)
    mobile = models.CharField(max_length=15)
    gender = models.CharField(max_length=10)
    city = models.CharField(max_length=100,null=False)
    address = models.TextField()
    fav_subject = models.CharField(max_length=100,null=False)
    email = models.EmailField(max_length=255,unique=True)
    password = models.CharField(max_length=100)
    eligible = models.BooleanField()
