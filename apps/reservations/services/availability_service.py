from apps.reservations.models import Reservation


def check_room_availability(room, start_date, end_date):
    overlapping_reservations = Reservation.objects.filter(
        room=room,
        start_date__lt=end_date,
        end_date__gt=start_date
    )

    return not overlapping_reservations.exists()