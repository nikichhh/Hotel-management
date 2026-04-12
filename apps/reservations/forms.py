from django import forms
from .models import Reservation
from apps.accounts.models import User


class ReservationForm(forms.ModelForm):
    guest = forms.ModelChoiceField(
        queryset=User.objects.filter(role='client'),
        required=False
    )

    class Meta:
        model = Reservation
        fields = ['room', 'guest', 'start_date', 'end_date']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

        if user.role == 'client':
            self.fields.pop('guest')