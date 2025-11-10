"""
view for room and booking model for client
"""
from rest_framework import viewsets
from HotelProject.hotel.models import Booking,Room
from HotelProject.hotel.serializers import BookingSerializer, RoomSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

