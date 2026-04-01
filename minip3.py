import tkinter as tk 
from tkinter import filedialog 
import pygame 
import os 
import sys

class LecteurMP3Optimise:
    def __init__(self, fenetre):
        self.fenetre = fenetre
        self.fenetre.title("Lecteur MP3 - Qualité Améliorée")        
        
        # Configuration audio optimale
        try:
            # Essayer avec les paramètres optimaux
            pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=4096)
            print("Initialisation audio réussie avec les paramètres optimaux")
        except pygame.error:
            # Si échec, essayer avec les paramètres par défaut
            print("Impossible d'initialiser avec les paramètres optimaux, utilisation des paramètres par défaut")
            pygame.mixer.init()
        
        self.musique_en_cours = None
        self.en_lecture = False
        
        # Interface
        self.setup_interface()
    
    def setup_interface(self):
        self.fenetre.geometry("400x150")
        
        # Cadre pour les boutons
        cadre_boutons = tk.Frame(self.fenetre)
        cadre_boutons.pack(pady=10)
        
        self.btn_charger = tk.Button(
            self.fenetre, 
            text="Choisir une musique", 
            command=self.charger_musique
        )
        self.btn_charger.pack(pady=5)
        
        self.btn_jouer = tk.Button(
            cadre_boutons, 
            text="▶", 
            width=5, 
            command=self.jouer_pause, 
            state=tk.DISABLED
        )
        self.btn_jouer.pack(side=tk.LEFT, padx=5)
        
        self.btn_stop = tk.Button(
            cadre_boutons, 
            text="■", 
            width=5, 
            command=self.arreter, 
            state=tk.DISABLED
        )
        self.btn_stop.pack(side=tk.LEFT, padx=5)
        
        # Barre de volume
        cadre_volume = tk.Frame(self.fenetre)
        cadre_volume.pack(pady=10)
        
        tk.Label(cadre_volume, text="Volume:").pack(side=tk.LEFT)
        
        self.volume = tk.DoubleVar()
        self.volume.set(0.7)  # Volume initial à 70%
        self.slider_volume = tk.Scale(
            cadre_volume, 
            from_=0, 
            to=100,
            orient=tk.HORIZONTAL,
            variable=self.volume,
            command=self.changer_volume
        )
        self.slider_volume.pack(side=tk.LEFT, padx=5)
        
        # Label d'information
        self.label_info = tk.Label(
            self.fenetre,
            text="Aucun fichier chargé",
            pady=5
        )
        self.label_info.pack()
        
        # Appliquer le volume initial
        self.changer_volume(None)
    
    def charger_musique(self):
        fichier = filedialog.askopenfilename(
            filetypes=[("Fichiers audio", "*.mp3 *.wav *.ogg")]
        )
        if fichier:
            self.musique_en_cours = fichier
            nom_court = os.path.basename(fichier)
            self.label_info.config(text=f"Chargé: {nom_court}")
            self.btn_jouer.config(state=tk.NORMAL)
            self.btn_stop.config(state=tk.NORMAL)
    
    def jouer_pause(self):
        if not self.en_lecture:
            try:
                pygame.mixer.music.load(self.musique_en_cours)
                pygame.mixer.music.play()
                self.btn_jouer.config(text="⏸")
                self.en_lecture = True
                # Mettre à jour le volume
                self.changer_volume(None)
            except pygame.error as e:
                self.label_info.config(text=f"Erreur: {str(e)}")
        else:
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.pause()
                self.btn_jouer.config(text="▶")
            else:
                pygame.mixer.music.unpause()
                self.btn_jouer.config(text="⏸")
    
    def arreter(self):
        pygame.mixer.music.stop()
        self.btn_jouer.config(text="▶")
        self.en_lecture = False
    
    def changer_volume(self, event):
        volume = self.volume.get() / 100.0
        pygame.mixer.music.set_volume(volume)
    
    def __del__(self):
        pygame.mixer.quit()

if __name__ == "__main__":
    racine = tk.Tk()
    app = LecteurMP3Optimise(racine)
    racine.mainloop()