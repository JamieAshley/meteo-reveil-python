from kivy.config import Config
Config.set('graphics', 'fullscreen', 'auto')

from kivy.core.window import Window
Window.clearcolor = (0, 0, 0, 1)  

from kivy.app import App
from kivy.clock import Clock

from meteo import get_meteo_et_citation
from affichage import InterfacePoetique
from reveil import ÉcranRéveil

class ReveilPoetique(App):
    def build(self):
        Window.bind(on_resize=self.on_resize)
        self.meteo, self.temp, self.citation = get_meteo_et_citation()
        self.interface = InterfacePoetique(self.meteo, self.temp, self.citation)

        self.accueil = ÉcranRéveil(
            callback_validation=self.lancer_affichage_principal,
            fond_image="assets/fonds_meteo/accueil.jpg"
        )
        self.accueil.meteo = self.meteo
        self.accueil.temp = self.temp
        self.accueil.citation = self.citation

        return self.accueil

    def lancer_affichage_principal(self):
        self.root.clear_widgets()
        self.root.add_widget(self.interface.get_layout())
        Clock.schedule_once(lambda dt: self.interface.update_background(), 0.5)
        Clock.schedule_once(lambda dt: self.interface.animate_widgets(), 0.7)

    def on_resize(self, instance, width, height):
        if hasattr(self, 'interface'):
            self.interface.update_layout(width, height)

if __name__ == '__main__':
    ReveilPoetique().run()