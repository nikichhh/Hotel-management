from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_reservation_view, name='create_reservation'),
    path('active/', views.active_reservations_view, name='active_reservations'),
]