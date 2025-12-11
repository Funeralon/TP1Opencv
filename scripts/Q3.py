import cv2 as cv
import numpy as np

# Charger une image couleur
img = cv.imread("images/chienchauve.jpg")  # Remplacez par le nom de votre image
if img is None:
    raise FileNotFoundError("L'image 'chienchauve.jpg' est introuvable.")

# Créer le négatif par inversion des niveaux de gris
negatif = 255 - img

# Sauvegarder l'image négative
cv.imwrite('images/chienchauve_negatif.jpg', negatif)
# Afficher l'image originale et son négatif
cv.imshow('Image Couleur', img)
cv.imshow('Négatif', negatif)
cv.waitKey(0)
cv.destroyAllWindows()
