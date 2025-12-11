import os
import sys

scripts = {
    '1': ('scripts/Q1.py', 'Créer une image blanche 16 bits'),
    '2': ('scripts/Q2.py', 'Créer un damier 16 bits'),
    '3': ('scripts/Q3.py', 'Négatif d’une image couleur'),
    '4': ('scripts/Q4.py', 'Script Q4'),
    '5': ('scripts/Defi1.py', 'Défi 1'),
    '6': ('scripts/Defi2.py', 'Défi 2'),
    '7': ('scripts/video.py', 'Script vidéo'),
    '8': ('scripts/matrice.py', 'Script matrice'),
    '9': ('scripts/HistorigrammeCouleur.py', 'Histogramme couleur'),
    '10': ('scripts/historigrammeGris.py', 'Histogramme gris'),
    '11': ('scripts/historigrammeVideo.py', 'Histogramme vidéo'),
    '12': ('scripts/3.py', 'Script 3'),
}

print('Choisissez le script à lancer:')
for k, v in scripts.items():
    print(f"{k}: {v[1]} ({v[0]})")

choix = input('Votre choix: ')
if choix in scripts:
    script = scripts[choix][0]
    os.system(f"python {script}")
else:
    print('Choix invalide.')
