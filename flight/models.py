from django.db import models

# Create your models here.
class Flight(models.Model):
    flight_no = models.CharField(max_length=10)
    airline = models.CharField(max_length=15)
    source = models.CharField(max_length=20)
    destination = models.CharField(max_length=16)
    date = models.DateField()
    departure = models.TimeField()
    arrival = models.TimeField()
    seats = models.IntegerField(default=60)
    price = models.DecimalField(max_digits=7,decimal_places=2)

    def __str__(self):
        return self.flight_no