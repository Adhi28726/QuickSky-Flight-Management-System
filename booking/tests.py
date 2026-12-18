from datetime import date, time
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from flight.models import Flight
from .models import Booking

class BookingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user('tester', password='Example-pass-123')
        self.flight = Flight.objects.create(flight_no='QS1', airline='QuickSky', source='Hyderabad', destination='Mumbai', date=date.today(), departure=time(9), arrival=time(11), seats=2, price=4000)
        self.url = reverse('book', args=[self.flight.pk])
    def test_login_required(self):
        self.assertEqual(self.client.get(reverse('my_bookings')).status_code, 302)
    def test_valid_and_duplicate_booking(self):
        self.client.force_login(self.user)
        data = {'pname': 'Test Passenger', 'snum': '1A'}
        self.assertEqual(self.client.post(self.url, data).status_code, 302)
        self.assertEqual(self.client.post(self.url, data).status_code, 200)
        self.assertEqual(Booking.objects.count(), 1)
    def test_invalid_seat(self):
        self.client.force_login(self.user)
        self.client.post(self.url, {'pname': 'Test', 'snum': '1C'})
        self.assertFalse(Booking.objects.exists())
    def test_cancel_owner_only(self):
        booking = Booking.objects.create(user=self.user, flight=self.flight, passenger='Test', seat_num='1A')
        other = User.objects.create_user('other')
        self.client.force_login(other)
        self.assertEqual(self.client.post(reverse('cancel', args=[booking.pk])).status_code, 404)
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(reverse('cancel', args=[booking.pk])).status_code, 405)
        self.assertEqual(self.client.post(reverse('cancel', args=[booking.pk])).status_code, 302)
        self.assertFalse(Booking.objects.exists())
