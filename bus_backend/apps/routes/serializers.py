# Django RestFramework tool for building API serialisers.
from rest_framework import serializers

from .models import Route, Stop, Trip


class RouteSerializer(serializers.ModelSerializer):
    """Serialises Route model for API responses."""

    class Meta:
        # Use the Route model for this serialiser.
        model = Route
        # Expose all model fields in the API.
        fields = "__all__"

class StopSerializer(serializers.ModelSerializer):
    """Serialise bus stop data for API responses."""

    class Meta:
        model = Stop
        fields = "__all__"

class TripSerializer(serializers.ModelSerializer):
    """Serialise trip data for API responses."""

    class Meta:
        model = Trip
        fields = "__all__"