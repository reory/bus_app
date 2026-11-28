import random
from pathlib import Path

from kivy.uix.screenmanager import Screen

from frontend.utils.constants import STOP_POSITIONS
from frontend.widgets.map_pin import MapPin


class MapScreen(Screen):
    """The application screen displaying interactive transit maps and routes."""

    stop_id = ""
    stop_name = ""

    def on_pre_enter(self, *args):
        """Run setup tasks just before the screen becomes visible."""

        image = self.ids.map_image
        image.source = ""

        path = Path(f"assets/maps/{self.stop_id}.png")

        if path.exists():
            self.ids.map_image.source = str(path)
        else:
            self.ids.map_image.source = "assets/maps/default.png"

        image.reload()

        # Load pin layer setup ---------------------

        # Clear everything in the map container.
        self.ids.map_container.clear_widgets()

        # re-add the map image first.
        self.ids.map_container.add_widget(image)

        if self.stop_id in STOP_POSITIONS:
            # Use the real-world coordinate if it exists
            pos = STOP_POSITIONS[self.stop_id]
        else:
            random.seed(self.stop_id)
            
            # Generate a fixed fractional position, keeping it away from the extreme edges
            pos ={
                "x": random.uniform(0.15, 0.85),
                "y": random.uniform(0.15, 0.85)
            }

            random.seed()

        # Add a test pin on top of the image.
        pin = MapPin(
            source="assets/maps/pin.png",
            size_hint=(None, None),
            size=(48, 48),
            pos_hint=pos,
            stop_id=self.stop_id,
        )

        # Add pin to the map.
        self.ids.map_container.add_widget(pin)

    def go_back(self):
        """Return to the stops screen via the screen manager."""

        # Go back to the stops screen.
        self.manager.current = "stops"
