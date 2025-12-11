import cv2 as cv
import numpy as np

def compute_histogram_ng(img, nb_classes):
    # S'assure que l'image est en niveaux de gris (2 dimensions)
    assert len(img.shape) == 2 

    if np.issubdtype(img.dtype, np.integer): 
        max_intensity = np.iinfo(img.dtype).max
    elif np.issubdtype(img.dtype, np.floating): 
        max_intensity = 1.0
    else:
        raise ValueError("Type d'image non supporté pour l'histogramme.")

    # Calcule l'histogramme
    hist = cv.calcHist(images=[img], channels=[0], mask=None, 
                       histSize=[nb_classes], ranges=[0, max_intensity])

    # Normalise l'histogramme
    hist = cv.normalize(hist, hist).flatten()

    # Crée une image noire pour dessiner l'histogramme
    hauteur, largeur = 512, 1024
    img_hist = np.zeros((hauteur, largeur), dtype=np.uint8)

    # Détermine la valeur maximale de l'histogramme
    max_val = hist.max()

    for h in range(nb_classes):
        # Calcule les coordonnées de la barre de l'histogramme
        p1 = (int(h * largeur / nb_classes), hauteur)
        p2 = (int((h + 1) * largeur / nb_classes), 
              int(hauteur - (hist[h] / max_val * hauteur)))

        # Dessine le rectangle rempli en blanc
        cv.rectangle(img_hist, p1, p2, (255), -1)
        
        # Dessine le contour du rectangle en gris (partie visible sur la 2ème image)
        cv.rectangle(img_hist, p1, p2, (127), 1)

    cv.imshow("Histogramme des niveaux de gris", img_hist)

filename = "images/IMG_09012.jpg" 
img_gray = cv.imread(filename, cv.IMREAD_GRAYSCALE)

if img_gray is None:
    print(f"Erreur : Impossible de lire l'image '{filename}'. Vérifiez le chemin.")
else:
    compute_histogram_ng(img_gray, 256)

    cv.waitKey(0)
    cv.destroyAllWindows()