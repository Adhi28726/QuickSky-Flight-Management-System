from datetime import date, timedelta, time
from django.core.management.base import BaseCommand
from flight.models import Flight

class Command(BaseCommand):
    help = 'Create fictional demonstration flights for tomorrow.'
    def handle(self, *args, **options):
        for number, destination, price in [('QS101', 'Mumbai', 4500), ('QS102', 'Bengaluru', 3800)]:
            Flight.objects.get_or_create(flight_no=number, date=date.today()+timedelta(days=1), defaults=dict(airline='QuickSky', source='Hyderabad', destination=destination, departure=time(9), arrival=time(11), seats=60, price=price))
        self.stdout.write(self.style.SUCCESS('Demo flights ready.'))
