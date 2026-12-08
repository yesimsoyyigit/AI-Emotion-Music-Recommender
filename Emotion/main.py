import cv2
from src.emotion_predict import predict_emotion 
from src.camera import get_webcam_stream, detect_and_crop_face 
from src.playlist_router import open_playlist 

# --- Sabitler ---
CONFIDENCE_THRESHOLD = 0.70  # %70 Güven eşiği
WAIT_KEY_TO_TRIGGER = ord('s') # Öneri sistemini başlatmak için 's' tuşu

def main():
    """Ana program akışı."""
    
    # ÖN AYARLAR (Kişiselleştirme)
    # Uluslararası arama için boş bırakılıyor.
    PREFERRED_LANGUAGE = ""

    try:
        # Kamera Başlatma (Kişi 1)
        cap = get_webcam_stream()
    except IOError as e:
        print(f"HATA: {e}")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        # KRİTİK DÜZELTME: Kamerayı yatay eksende ters çevir (1, ayna yansımasını düzeltir)
        frame = cv2.flip(frame, 1) 
            
        # Yüz Tespiti (Kişi 1)
        coords, face_roi = detect_and_crop_face(frame)

        emotion_label = "Yüz Aranıyor..."
        confidence = 0.0

        if coords is not None:
            (x, y, w, h) = coords
            
            # Duygu Tahmini (Kişi 2)
            emotion_label, confidence = predict_emotion(face_roi)

            # Ekrandaki dikdörtgeni ve metni çizme
            color = (0, 255, 255) if confidence >= CONFIDENCE_THRESHOLD else (0, 0, 255)
            cv2.putText(frame, f"{emotion_label} ({confidence*100:.1f}%)", (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            
            # Düşük Güven Uyarısı
            if confidence < CONFIDENCE_THRESHOLD:
                 cv2.putText(frame, "Belirsiz", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                 
        else:
            # Yüz bulunamazsa
            cv2.putText(frame, "Yüz Aranıyor...", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        # Kullanıcı talimatları
        cv2.putText(frame, "Oneri Icin 's', Cikmak Icin 'q'", (50, frame.shape[0]-20), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow("Duygu Bazli Sarki Oneri Sistemi", frame)

        # Çıkış ve Öneri Kontrolleri
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        
        # Öneri Başlatma Tuşu (s)
        if key == WAIT_KEY_TO_TRIGGER and confidence >= CONFIDENCE_THRESHOLD:
            # Öneri Modülü Çağrısı (Kişi 3)
            open_playlist(emotion_label, language=PREFERRED_LANGUAGE)
            break # Öneri yapıldıktan sonra döngüden çık

    # Kaynakları Serbest Bırak
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()