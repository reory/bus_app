# These serialisers convert database objects into clean JSON responses for
# Kivy to interpret.


from rest_framework import serializers

from bus_backend.apps.users.models import UserFavourite

from .models import Alert, Route, Stop


class RouteSerializer(serializers.ModelSerializer):
    """Serialise route data for API responses."""

    text = serializers.CharField(source="short_name")

    class Meta:
        # The model this serialiser represents.
        model = Route
        # Only expose the route ID and the text to the front end.
        fields = ("route_id", "text", "short_name", "long_name")

class StopSerializer(serializers.ModelSerializer):
    """Serialise bus stop data for API responses."""

    class Meta:
        model = Stop
        fields = ("stop_id", "name")

class AlertSerializer(serializers.ModelSerializer):
    """Serialise service alert data for API responses."""

    title = serializers.SerializerMethodField()
    description = serializers.CharField(source="message")
    severity = serializers.SerializerMethodField()

    class Meta:
        model = Alert
        fields = ("title", "description", "severity")

    def get_title(self, obj):
        """Return the alert title."""

        return "Service Alert"
    
    def get_severity(self, obj):
        """Return the alert severity level."""

        return "info"

class UserFavouriteSerializer(serializers.ModelSerializer):
    """Serialise user favourite route and stop data."""

    class Meta:
        model = UserFavourite
        fields = ("id", "stop_id", "route_id", "nickname", "created_at")