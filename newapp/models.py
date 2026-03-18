from django.db import models

class Member(models.Model):
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    username = models.CharField(max_length=100)
    dob = models.DateTimeField()
    email = models.EmailField(unique=True)
    std_code = models.CharField(max_length=3)
    contact = models.CharField(max_length=10, unique=True)
    address = models.CharField(max_length=200)
    district = models.CharField(max_length=20)
    state = models.CharField(max_length=50)
    pincode = models.CharField(max_length=6)
    country = models.CharField(max_length=100)

