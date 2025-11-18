from datetime import datetime
from django.db import models
from users.models import CustomUser
from exercise.models import Exercise


class WorkingSet(models.Model):
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)
    reps = models.IntegerField()
    num_sets = models.IntegerField()
    weight_used = models.IntegerField(null=True, blank=True)
    day = models.DateField(default=datetime.now())
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True)
    note = models.TextField(null=True, blank=True)
    def __str__(self):
        return f"{self.user} {self.note} {self.day}"