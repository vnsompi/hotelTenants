"""
model for hotel
"""
from django.db import models
from django.utils.translation import gettext_lazy as _

class Room(models.Model):
    class RoomType(models.TextChoices):
        SINGLE = "single", _("Single")
        DOUBLE = "double", _("Double")
        TWIN = "twin", _("Twin")
        SUITE = "suite", _("Suite")
        DELUXE = "deluxe", _("Deluxe")
        FAMILY = "family", _("Family")

    number = models.CharField(max_length=10)
    type = models.CharField(max_length=20, choices=RoomType.choices, default=RoomType.SINGLE,)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)

class Booking(models.Model):
    guest_name = models.CharField(max_length=100)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
