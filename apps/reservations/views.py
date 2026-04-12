from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ReservationForm
from .services import reservation_service

# Create your views here.
@login_required
def create_reservation_view(request):
    if request.method == "POST":
        form = ReservationForm(request.POST, user=request.user)

        if form.is_valid():
            try:
                guest = request.user if request.user.role == 'client' else form.cleaned_data['guest']

                reservation_service.create_reservation(
                    created_by=request.user,
                    guest=guest,
                    room=form.cleaned_data['room'],
                    start_date=form.cleaned_data['start_date'],
                    end_date=form.cleaned_data['end_date']
                )

                return redirect('active_reservations')

            except Exception as e:
                form.add_error(None, str(e))
    else:
        form = ReservationForm(user=request.user)

    return render(request, 'reservations/create.html', {'form': form})
    
@login_required
def active_reservations_view(request):
    from datetime import date
    today = date.today()

    if request.user.role == 'client':
        reservations = request.user.guest_reservations.filter(
            start_date__lte=today,
            end_date__gte=today
        )
    else:
        reservations = reservation_service.get_active_reservations()

    return render(request, 'reservations/active.html', {'reservations': reservations})
