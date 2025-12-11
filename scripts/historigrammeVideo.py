import cv2 as cv
import numpy as np

def main():
    cap = cv.VideoCapture(0)

    if not cap.isOpened():
        print("Erreur : Impossible d'ouvrir la caméra.")
        return

    hist_height = 400
    hist_width = 512
    nb_classes = 256
    bin_w = int(round(hist_width / nb_classes))
    
    print("Appuyez sur 'q' pour quitter.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Erreur de lecture du flux.")
            break

        hist_img = np.zeros((hist_height, hist_width, 3), dtype=np.uint8)

        colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)] 
        bgr_planes = cv.split(frame)

        for (plane, color) in zip(bgr_planes, colors):
            hist = cv.calcHist([plane], [0], None, [nb_classes], [0, 256])
            
            cv.normalize(hist, hist, 0, hist_height, cv.NORM_MINMAX)
            
            hist = np.int32(np.around(hist))
          
            pts = []
            for i in range(nb_classes):
                pts.append((i * bin_w, hist_height - hist[i][0])) 
            
            pts = np.array(pts, np.int32)
            cv.polylines(hist_img, [pts], isClosed=False, color=color, thickness=2)

        cv.imshow('Flux Video', frame)
        cv.imshow('Histogramme Temps Reel', hist_img)

        if cv.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv.destroyAllWindows()

if __name__ == "__main__":
    main()