import cv2

# Haar Cascade Sınıflandırıcısını yükle
FACE_CLASSIFIER = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def get_webcam_stream():
    """Webcam akışını başlatır ve yakalama nesnesini döndürür."""
    # Genellikle yüksek çözünürlük yerine daha hızlı kare hızı istenir (0)
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise IOError("Webcam açılamadı!")
    return cap

def detect_and_crop_face(frame):
    """
    Bir karede yüzü tespit eder ve en büyük (odak) yüzü kırpar.
    """
    # Ön İşleme: Gri tonlama, tespit için şarttır.
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Yüz tespiti yap (Optimize edilmiş Haar Cascade parametreleri)
    # scaleFactor: 1.1 (Daha ince adımlarla tarama, tespit hassasiyetini artırır.)
    # minNeighbors: 3 (Daha az komşu onayıyla tespit yapar, karışık sahnelerde kayıp azalır.)
    faces = FACE_CLASSIFIER.detectMultiScale(
        gray, 
        scaleFactor=1.1, 
        minNeighbors=3, 
        minSize=(30, 30) # Tespit edilen en küçük yüz boyutu
    )
    
    # ------------------------------------------------------------------
    # ODAK KİŞİ SEÇİM MANTIĞI: En Büyük Yüzü Seçme
    # ------------------------------------------------------------------

    if len(faces) > 0:
        # max(faces, key=...) fonksiyonu, faces listesindeki yüzlerden
        # alanı (genişlik * yükseklik) en büyük olanını seçer.
        # Bu, kameraya en yakın olan kişiye odaklanmayı sağlar.
        (x, y, w, h) = max(faces, key=lambda f: f[2] * f[3])
        
        # Yüzün Kırpılmış Bölgesi
        face_roi = frame[y:y+h, x:x+w]
        
        # Geri döndür: Koordinatlar ve Kırpılmış Yüz
        return (x, y, w, h), face_roi
    else:
        # Yüz bulunamazsa None döndür
        return None, None