from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout
from kivy.animation import Animation
from kivy.clock import Clock
from datetime import datetime
import os
import locale

try:
    locale.setlocale(locale.LC_TIME, 'fr_FR.UTF-8')
except:
    locale.setlocale(locale.LC_TIME, 'French')

class InterfacePoetique:
    def __init__(self, meteo, temp, citation):
        self.meteo = meteo
        self.temp = temp
        self.citation = citation

        self.color_index = 0
        self.scroll_index = 0

     
        self.colors_meteo = [(1, 0.8, 0, 1), (1, 0.9, 0.5, 1), (1, 1, 0.7, 1)]
        self.colors_temp  = [(0, 0.8, 1, 1), (0.4, 0.9, 1, 1), (0.6, 1, 1, 1)]
        self.colors_cit   = [(1, 0.5, 0, 1), (1, 0.7, 0.2, 1), (1, 0.9, 0.5, 1), (1, 0.6, 0.1, 1)]

        Window.bind(on_resize=self.on_resize)
        self.root = FloatLayout()

        self.bg_image = Image(source="assets/fonds_meteo/default.jpg", allow_stretch=True, keep_ratio=False, opacity=0)

        self.label_meteo    = Label(text=f"Météo : {self.meteo}", bold=True, opacity=0)
        self.label_temp     = Label(text=f"Température : {self.temp}°C", bold=True, opacity=0)
        self.label_heure    = Label(text="", bold=True, opacity=0)
        self.label_jour     = Label(text="", bold=True, opacity=0)
        self.label_citation = Label(text=f"\"{self.citation}\"", bold=True, opacity=0)

        self.root.add_widget(self.bg_image)
        for widget in [self.label_meteo, self.label_temp, self.label_heure, self.label_jour, self.label_citation]:
            self.root.add_widget(widget)

        self.update_layout(*Window.size)
        Clock.schedule_interval(self.update_time, 1)
        Clock.schedule_interval(self.scroll_citation, 0.2)
        Clock.schedule_interval(self.animate_colors, 1.5)

    def get_layout(self):
        return self.root

    def update_background(self):
        fond_path = f"assets/fonds_meteo/{self.meteo}.jpg"
        self.bg_image.source = fond_path if os.path.exists(fond_path) else "assets/fonds_meteo/default.jpg"

    def animate_widgets(self):
        for widget in [self.bg_image, self.label_meteo, self.label_temp, self.label_heure, self.label_jour, self.label_citation]:
            Animation(opacity=1, duration=1.2).start(widget)

    def update_layout(self, width, height):
        self.label_meteo.font_size    = int(height * 0.09)
        self.label_temp.font_size     = int(height * 0.10)
        self.label_heure.font_size    = int(height * 0.18)
        self.label_jour.font_size     = int(height * 0.07)
        self.label_citation.font_size = int(height * 0.08)

        placements = {
            self.label_meteo:    {'center_x': 0.5, 'y': 0.85},
            self.label_temp:     {'center_x': 0.5, 'y': 0.75},
            self.label_jour:     {'center_x': 0.5, 'y': 0.65},
            self.label_heure:    {'center_x': 0.5, 'center_y': 0.5},
            self.label_citation: {'center_x': 0.5, 'y': 0.05}
        }

        for widget in placements:
            widget.size_hint = (1, None)
            widget.height = widget.font_size * 1.3
            widget.pos_hint = placements[widget]

    def on_resize(self, instance, width, height):
        self.update_layout(width, height)

    def update_time(self, dt):
        now = datetime.now()
        self.label_heure.text = now.strftime("%H:%M:%S")
        self.label_jour.text = now.strftime("%A %d %B %Y")

    def scroll_citation(self, dt):
        s = self.citation
        scrolled = s[self.scroll_index:] + "   " + s[:self.scroll_index]
        self.label_citation.text = f"\"{scrolled}\""
        self.scroll_index = (self.scroll_index + 1) % len(s)

    def animate_colors(self, dt):
        self.label_meteo.color    = self.colors_meteo[self.color_index % len(self.colors_meteo)]
        self.label_temp.color     = self.colors_temp[self.color_index % len(self.colors_temp)]
        self.label_citation.color = self.colors_cit[self.color_index % len(self.colors_cit)]
        self.color_index += 1