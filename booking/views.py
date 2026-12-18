from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db import IntegrityError, transaction
from flight.models import Flight
from .models import Booking

@login_required
def book_flight(request, flight_id):
    flight = get_object_or_404(Flight, pk=flight_id)
    seats = [f"{i//6+1}{'ABCDEF'[i%6]}" for i in range(min(max(flight.seats, 0), 594))]
    booked = set(Booking.objects.filter(flight=flight).values_list('seat_num', flat=True))
    available = [seat for seat in seats if seat not in booked]
    error = None
    if request.method == 'POST':
        passenger = request.POST.get('pname', '').strip()
        seat = request.POST.get('snum', '')
        if not passenger or len(passenger) > 30 or seat not in available:
            error = 'Enter a valid passenger name and available seat.'
        else:
            try:
                with transaction.atomic():
                    booking = Booking.objects.create(user=request.user, flight=flight, passenger=passenger, seat_num=seat)
                return redirect('confirmation', id=booking.pk)
            except IntegrityError:
                error = 'This seat is no longer available. Please try another.'
                available = [s for s in available if s != seat]
    return render(request, 'booking_form.html', {'data': flight, 'available': available, 'error': error})

@login_required
def confirmation(request, id):
    return render(request, 'confirm.html', {'key': get_object_or_404(Booking, pk=id, user=request.user)})

@login_required
def my_bookings(request):
    return render(request, 'mybook.html', {'data': Booking.objects.filter(user=request.user).select_related('flight').order_by('-booking_date')})

@login_required
@require_POST
def cancel(request, id):
    get_object_or_404(Booking, pk=id, user=request.user).delete()
    return redirect('my_bookings')
