from django.db import models
from django.contrib.auth.models import User
from flight.models import Flight
# Create your models here.
class Booking(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    flight = models.ForeignKey(Flight,on_delete=models.CASCADE)

    passenger = models.CharField(max_length=30)
    seat_num = models.CharField(max_length=3)
    booking_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["flight", "seat_num"], name="unique_flight_seat")]

    def __str__(self):
        return self.user.username + self.flight.flight_no