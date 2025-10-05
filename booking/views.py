from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from travel.models import TravelOption
from .models import Booking
from .forms import BookingForm

@login_required
def book_travel(request, travel_id):
    travel = get_object_or_404(TravelOption, travel_id=travel_id)
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.travel_option = travel
            booking.total_price = travel.price * booking.number_of_seats
            if booking.number_of_seats <= travel.available_seats:
                travel.available_seats -= booking.number_of_seats
                travel.save()
                booking.save()
                return redirect('my_bookings')
            else:
                form.add_error('number_of_seats', 'Not enough seats available')
    else:
        form = BookingForm()
    return render(request, 'booking/booking_form.html', {'form': form, 'travel': travel})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'booking/booking_list.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, booking_id=booking_id, user=request.user)

    if booking.status == "Confirmed":  # Only allow restoring if it was confirmed
        travel = booking.travel_option
        travel.available_seats += booking.number_of_seats
        travel.save()

        booking.status = "Cancelled"
        booking.save()

    return redirect('my_bookings')
