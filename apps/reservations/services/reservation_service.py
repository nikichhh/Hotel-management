from apps.reservations.models import Reservation
from .availability_service import check_room_availability


def validate_dates(start_date, end_date):
    if start_date >= end_date:
        raise Exception("Start date must be before end date.")
    
def create_reservation(created_by, guest, room, start_date, end_date):
    validate_dates(start_date, end_date)

    if not check_room_availability(room, start_date, end_date):
        raise Exception("Room is not available for the selected dates.")

    reservation = Reservation.objects.create(
        created_by=created_by,
        guest=guest,
        room=room,
        start_date=start_date,
        end_date=end_date
    )
    return reservation