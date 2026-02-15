from django.db import models
from django.contrib.auth.models import AbstractUser
from encrypted_model_fields.fields import EncryptedTextField



class User(AbstractUser):
    ROLE_CHOICES = [
    ('community','Community'),
    ('asha','health Worker'),
    ('admin','Admin'),
    ]
    role = models.CharField(max_length = 20, choices = ROLE_CHOICES, blank=False, null=False)
    email = models.EmailField(unique=True) 
    

class HealthReport(models.Model):
    user = models.ForeignKey(User ,on_delete = models.CASCADE)
    symptoms = EncryptedTextField()
    notes = EncryptedTextField(blank = True,null = True)
    timestamp = models.DateTimeField(auto_now_add = True)
    lat = models.FloatField(blank = True,null = True)
    lon = models.FloatField(blank = True,null = True)

class WaterReport(models.Model):
    user = models.ForeignKey(User ,on_delete = models.CASCADE)
    ph = models.FloatField()
    turbidity = models.FloatField()
    notes = EncryptedTextField(blank = True,null = True)
    timestamp = models.DateTimeField(auto_now_add = True)
    lat = models.FloatField(blank = True,null = True)
    lon = models.FloatField(blank = True,null = True)
