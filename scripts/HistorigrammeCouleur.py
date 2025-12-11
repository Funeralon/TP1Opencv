import cv2 as cv
import numpy as np

def compute_histogram_color(img, nb_classes=256):
    assert len(img.shape) == 3, "L'image doit être en couleur (3 canaux)"

    hauteur, largeur = 512, 1024
    
    img_hist_superpose = np.zeros((hauteur, largeur, 3), dtype=np.uint8)
    
    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)] # Bleu, Vert, Rouge
    labels = ['Canal Bleu', 'Canal Vert', 'Canal Rouge']

    for i, color in enumerate(colors):
        
        hist = cv.calcHist([img], [i], None, [nb_classes], [0, 256])
        
        cv.normalize(hist, hist, 0, hauteur, cv.NORM_MINMAX)
                
        hist = hist.flatten()
        
        bin_w = int(round(largeur / nb_classes))

        for j in range(nb_classes - 1):
            x1 = j * bin_w
            y1 = int(hauteur - hist[j]) # Inversé car l'axe Y va vers le bas
            
            x2 = (j + 1) * bin_w
            y2 = int(hauteur - hist[j+1])
            
            cv.line(img_hist_superpose, (x1, y1), (x2, y2), color, 2)

    cv.imshow("Histogramme Couleur Superpose", img_hist_superpose)


filename = "images/IMG_09012.jpg" 
img_color = cv.imread(filename) 

if img_color is None:
    print("Erreur de chargement de l'image.")
else:
    compute_histogram_color(img_color)

    cv.waitKey(0)
    cv.destroyAllWindows()