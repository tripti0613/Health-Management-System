from django.db import models
from django.contrib.auth.models import User

class HealthRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    height = models.FloatField()
    weight = models.FloatField()
    bmi = models.FloatField(blank=True, null=True)
    category = models.CharField(max_length=20, blank=True)
    diet_plan = models.TextField(blank=True)

    def __str__(self):
        return f"Record {self.id}"
