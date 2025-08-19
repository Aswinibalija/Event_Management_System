from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    organizer = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200)
    ticket_price = models.DecimalField(max_digits=8, decimal_places=2, default=0.0)
    capacity = models.PositiveIntegerField(default=50)

    def __str__(self):
        return self.title
