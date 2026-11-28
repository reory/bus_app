# Base class for building API endpoints.
# Random module to simulate randomness in bus arrival times.
import random

# Standard JSON response wrapper.
from rest_framework.response import Response
from rest_framework.views import APIView

from api.models import Stop as APIStop
from bus_backend.apps.users.models import User, UserFavourite

# Import the database models.
from .models import Alert, Route

# Serialisers convert models to JSON.
from .serializers import (
    AlertSerializer,
    RouteSerializer,
    StopSerializer,
    UserFavouriteSerializer,
)

"""
API views read from projection models only.
GTFS truth is never queried directly from this layer.
"""


class UserFavouriteListView(APIView):
    """Handles listing and creating user favourite pinned stops."""

    def get(self, request):
        """Return the user's favourite stops."""

        username = request.query_params.get("username", "admin")
        favourites = UserFavourite.objects.filter(user__username=username)
        serializer = UserFavouriteSerializer(favourites, many=True)
        return Response(serializer.data)

    def post(self, request):
        """Create a new user favourite stop."""

        username = request.data.get("username", "admin35")
        user, _ = User.objects.get_or_create(username=username)

        # Check if already favourited to prevent duplicates
        stop_id = request.data.get("stop_id")
        if UserFavourite.objects.filter(user=user, stop_id=stop_id).exists():
            return Response({"detail": "Stop already favourited."}, status=400)


        serializer = UserFavouriteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class RouteListView(APIView):
    """Handles GET requests for listing all available bus routes."""

    def get(self, request):
        """Return all available bus routes."""

        # Fetch all route records from the database.
        routes = Route.objects.all()
        # Convert the queryset into JSON friendly format.
        serializer = RouteSerializer(routes, many=True)
        # Send JSON back to the frontend (Kivy)
        return Response(serializer.data)


class StopListView(APIView):
    """Returns all stops belonging to a specific route."""

    def get(self, request, route_id):
        """Return stops for the specified route."""

        # Filter stops by the given route ID.
        stops = APIStop.objects.filter(route__route_id=route_id)
        # Serialise the list of stops.
        serializer = StopSerializer(stops, many=True)

        # Return JSON back to the frontend.
        return Response(serializer.data)


class PredictionView(APIView):
    """Provides arrival predictions for a given route and stop."""

    def get(self, request, route_id, stop_id):
        """Return arrival predictions for a route and stop."""

        # Base arrival time for the route.
        base_minutes = 3

        # Stable offset per stop (0-5 mins.)
        stop_offset = abs(hash(stop_id)) % 6

        # Small random jitter (0-2 mins)
        jitter = random.randint(0, 2)

        minutes = base_minutes + stop_offset + jitter
        next_minutes = minutes + random.randint(5, 8)

        # Gives the illusion
        # that bus arrival times will vary depending on different stops.
        return Response(
            {
                "arrival_time": f"{minutes} min",
                "next_arrival": f"{next_minutes} min",
                "status": "On time" if minutes < 10 else "Delayed",
            }
        )


class AlertListView(APIView):
    """Returns all active alerts, newest first."""

    def get(self, request):
        """Return active service alerts."""

        # Sort alerts by newest first.
        alerts = Alert.objects.all().order_by("-created_at")
        # Convert alerts to JSON format.
        serializer = AlertSerializer(alerts, many=True)

        # Send JSON to the frontend (Kivy)
        return Response(serializer.data)
