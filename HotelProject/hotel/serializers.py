"""
serializers for rooms and bookings models
"""

from rest_framework import serializers
from HotelProject.hotel.models import Booking, Room


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields =['id','guest_name','room','check_in','check_out','created_at']



class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields  = ['id','number','type','price_per_night']
