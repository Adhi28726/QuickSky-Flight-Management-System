from django.urls import path
from .views import *

urlpatterns = [
    path("confirmation/<int:id>/", confirmation, name="confirmation"),
    path('booking/<int:flight_id>',book_flight,name='book'),
    path('mybookings/',my_bookings,name='my_bookings'),
    path('cancel/<int:id>',cancel,name='cancel')
]