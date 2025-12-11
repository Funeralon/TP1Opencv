import cv2 as cv
import numpy as np

# Création d'une image de taille 512x256 (256 lignes et 512 colonnes)
# en niveau de gris (1 canal) codée à l'aide d'unsigned short (np.uint16)
# Les valeurs des pixels sont comprises entre 0 (noir) et 65535 (blanc)

imgNG = np.zeros((256,512,1), np.uint16)
imgNG.fill(65535)


# Création d'un damier 16 bits, 256x512, 1 canal
damier = np.zeros((256, 512, 1), np.uint16)
taille_case = 32  # taille d'une case du damier
for i in range(0, 256, taille_case):
	for j in range(0, 512, taille_case):
		if (i // taille_case + j // taille_case) % 2 == 0:
			damier[i:i+taille_case, j:j+taille_case] = 65535

cv.imshow('Damier 16 bits', damier)
cv.waitKey(0)
cv.destroyAllWindows()