"""
routing for room and booking models
"""
from rest_framework import routers
from HotelProject.hotel.views import RoomViewSet, BookingViewSet

router = routers.DefaultRouter()
router.register(r'rooms', RoomViewSet)
router.register(r'bookings', BookingViewSet)