from django.db import models
from apps.hotels.models import Room


class Reservation(models.Model):
    created_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.CASCADE,
        related_name='created_reservations'
    )

    guest = models.ForeignKey(
        'accounts.User',
        on_delete=models.CASCADE,
        related_name='guest_reservations'
    )

    room = models.ForeignKey(Room, on_delete=models.CASCADE)

    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)