from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from datetime import datetime
import json, os
from kivy.graphics import Color, RoundedRectangle

class ÉcranRéveil(FloatLayout):
    def __init__(self, callback_validation, fond_image="assets/fonds_meteo/accueil.jpg", **kwargs):
        super().__init__(**kwargs)
        self.callback_validation = callback_validation
        self.fond = fond_image
        self.reveil_path = "assets/etat_reveil.json"
        self.reveil_heure = None
        
        self.alarme_active = False
        self.sound = SoundLoader.load("assets/sounds/alarm.wav")

        self.meteo = ""
        self.temp = ""
        self.citation = ""

        self.build_interface()

    def build_interface(self):
        self.bg_image = Image(source=self.fond, allow_stretch=True, keep_ratio=False,
                              size_hint=(1, 1), pos_hint={"x": 0, "y": 0})
        self.add_widget(self.bg_image)
        
         
        self.hint_label = Label(
            text="À quelle heure veux-tu accueillir ton matin ? (HH:MM)",
            color=(0, 0, 1, 1),  
            font_size=24,
            size_hint=(0.65, None), height=65,
            pos_hint={"center_x": 0.54, "y": 0.54},
            halign="left", valign="middle"
        )
        self.hint_label.bind(size=self.hint_label.setter("text_size"))
        self.add_widget(self.hint_label)

        self.input = TextInput(
            foreground_color=(1, 1, 1, 1), 
            background_color=(0, 0, 0, 0),  
            cursor_color=(0, 0, 1, 1),
            font_size=24,
            multiline=False,
            padding=[20, 20],
            size_hint=(0.65, None), height=65,
            pos_hint={"center_x": 0.5, "y": 0.54},
            background_normal='', background_active=''
        )

       
        with self.input.canvas.before:
            Color(0, 0, 0, 0.5)
            self.input_border = RoundedRectangle(pos=self.input.pos, size=self.input.size, radius=[12])
        self.input.bind(pos=lambda *args: setattr(self.input_border, 'pos', self.input.pos))
        self.input.bind(size=lambda *args: setattr(self.input_border, 'size', self.input.size))

        def cacher_hint(instance, value):
            self.hint_label.opacity = 0 if value else 1
        self.input.bind(text=cacher_hint)

        self.add_widget(self.input)

        self.bouton = Button(text="Valider et commencer",
                             font_size=22,
                             size_hint=(0.4, None), height=55,
                             pos_hint={"center_x": 0.5, "y": 0.44},
                             background_normal='', background_color=(1, 1, 1, 0.3),
                             color=(0, 0, 0, 1))
        with self.bouton.canvas.before:
            Color(1, 1, 1, 0.6)
            self.bouton_border = RoundedRectangle(pos=self.bouton.pos, size=self.bouton.size, radius=[18])
        self.bouton.bind(pos=lambda *args: setattr(self.bouton_border, 'pos', self.bouton.pos))
        self.bouton.bind(size=lambda *args: setattr(self.bouton_border, 'size', self.bouton.size))

        def on_enter(instance): instance.background_color = (0.3, 0.7, 1, 0.7)
        def on_leave(instance): instance.background_color = (1, 1, 1, 0.3)
        self.bouton.bind(on_enter=on_enter, on_leave=on_leave)
        self.bouton.bind(on_release=self.valider_heure)
        self.add_widget(self.bouton)

    def valider_heure(self, instance):
        texte = self.input.text.strip()
        try:
            self.reveil_heure = datetime.strptime(texte, "%H:%M").time()
            self.sauvegarder_heure()
            self.callback_validation()
            Clock.schedule_interval(self.verifier_reveil, 1)
        except:
            self.input.text = ""
            self.input.hint_text = " Format invalide — HH:MM"
    def valider_heure(self, instance):
        texte = self.input.text.strip()
        try:
            self.reveil_heure = datetime.strptime(texte, "%H:%M").time()
            self.sauvegarder_heure()
            self.callback_validation()
            Clock.schedule_interval(self.verifier_reveil, 1)
        except:
            self.input.text = ""
            self.input.hint_text = " Format invalide — HH:MM"
            self.hint_label.opacity = 0  

    def verifier_reveil(self, dt):
        if not self.reveil_heure or self.alarme_active:
            return
        maintenant = datetime.now().time()
        if maintenant.hour == self.reveil_heure.hour and maintenant.minute == self.reveil_heure.minute:
            self.declencher_reveil()
            self.alarme_active = True

    def declencher_reveil(self):
        self.clear_widgets()
        fond_reveil = Image(source="assets/fonds_meteo/default.jpg", allow_stretch=True, keep_ratio=False)
        self.add_widget(fond_reveil)
        
        
        if self.sound: self.sound.play()
        
        message = Label(text="IL EST TEMPS DE VOUS RÉVEILLER",
                        font_size=70, bold=True,
                        halign="center", valign="middle",
                        pos_hint={"center_x": 0.5, "center_y": 0.6},
                        color=(1, 0.3, 0.3, 1))
        message.bind(size=message.setter('text_size'))
        self.add_widget(message)

        bouton_stop = Button(text="Arrêter l'alarme",
                            size_hint=(0.4, None), height=60,
                            pos_hint={"center_x": 0.5, "y": 0.1},
                            font_size=22,
                            background_normal='',
                            background_color=(1, 0.4, 0.4, 0.9),
                            color=(1, 1, 1, 1))
        bouton_stop.bind(on_release=lambda x: self.afficher_bonjour(fond_reveil))
        self.add_widget(bouton_stop)

    def afficher_bonjour(self, fond):
        self.clear_widgets()
        self.add_widget(fond)

        if self.sound: self.sound.stop()

        bonjour = Label(text="BONJOUR",
                        font_size=70, bold=True,
                        halign="center", valign="middle",
                        pos_hint={"center_x": 0.5, "center_y": 0.6},
                        color=(1, 0.85, 0.2, 1))
        bonjour.bind(size=bonjour.setter('text_size'))
        self.add_widget(bonjour)

        Clock.schedule_once(lambda dt: self.afficher_details(fond), 3)

    def afficher_details(self, fond):
        self.clear_widgets()
        self.add_widget(fond)

        now = datetime.now().strftime("%A %d %B %Y")
        texte = f"[color=ffd700][b]{now}[/b][/color]\n\n" \
                f"[color=00ffff]Météo : {self.meteo} — {self.temp}°C[/color]\n\n" \
                f"[color=ff99cc]\"{self.citation}\"[/color]"

        details = Label(text=texte,
                        font_size=60,
                        markup=True,
                        halign="center",
                        valign="middle",
                        pos_hint={"center_x": 0.5, "center_y": 0.6})
        details.bind(size=details.setter('text_size'))
        self.add_widget(details)

        bouton = Button(text="Commencer la journée",
                        size_hint=(0.5, None), height=50,
                        pos_hint={"center_x": 0.5, "y": 0.05},
                        font_size=20,
                        background_normal='',
                        background_color=(0.2, 0.6, 1, 0.8),
                        color=(1, 1, 1, 1))
        with bouton.canvas.before:
            Color(1, 1, 1, 0.6)
            self.bouton_final_border = RoundedRectangle(pos=bouton.pos, size=bouton.size, radius=[18])
        bouton.bind(pos=lambda *args: setattr(self.bouton_final_border, 'pos', bouton.pos))
        bouton.bind(size=lambda *args: setattr(self.bouton_final_border, 'size', bouton.size))

        bouton.bind(on_release=self.retour_principal)
        self.add_widget(bouton)

    def retour_principal(self, *args):
        self.clear_widgets()
        self.callback_validation()
        if self.sound: self.sound.stop()

    def sauvegarder_heure(self):
        with open(self.reveil_path, "w", encoding="utf-8") as f:
            json.dump({"heure": self.reveil_heure.strftime("%H:%M")}, f)

    def charger_heure(self):
        if os.path.exists(self.reveil_path):
            try:
                with open(self.reveil_path, "r", encoding="utf-8") as f:
                    heure_str = json.load(f).get("heure")
                    self.reveil_heure = datetime.strptime(heure_str, "%H:%M").time()
            except:
                self.reveil_heure = None