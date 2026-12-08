import os
import io
import cv2
import numpy as np
import base64
from PIL import Image
from flask import Flask, render_template, request, redirect, url_for

# KRİTİK DÜZELTME: predict_emotion import'u eklendi
from src.emotion_predict import predict_emotion 
from src.playlist_router import get_playlists 

app = Flask(__name__)

# --- UÇ NOKTALARI (ROUTES) ---

@app.route('/', methods=['GET'])
def index():
    """Ana sayfa: Fotoğraf çekme/yükleme arayüzünü yükler."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Kamera/Galeri görüntüsünü ve dil seçimini alır, duyguyu tahmin eder ve sonuç sayfasını döndürür."""
    if 'image' not in request.form:
        return redirect(url_for('index'))

    # Dil verisini al (language_select alanı index.html'den gelir)
    selected_language = request.form.get('language_select', '')
    image_data_url = request.form['image']
    
    # 1. Base64 String'ini Temizle ve Çöz
    if 'base64,' in image_data_url:
        base64_img_raw = image_data_url.split('base64,')[1]
    else:
        base64_img_raw = image_data_url 
        
    try:
        image_bytes_decoded = base64.b64decode(base64_img_raw)
    except Exception as e:
        print(f"Base64 çözme hatası: {e}")
        return render_template('result.html', data={'emotion': "HATA: Görüntü Çözülemedi", 'confidence': 0})

    emotion = "Yüz Bulunamadı"
    confidence = 0.0
    
    try:
        img = Image.open(io.BytesIO(image_bytes_decoded))
        frame_np = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    except Exception as e:
        print(f"Pillow görüntü açma hatası: {e}")
        return render_template('result.html', data={'emotion': "HATA: Geçerli Resim Değil", 'confidence': 0})


    # 3. Yüz Tespiti (Haar Cascade - Stabilite İçin)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    gray = cv2.cvtColor(frame_np, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    
    if len(faces) > 0:
        (x, y, w, h) = max(faces, key=lambda f: f[2] * f[3])
        face_roi = frame_np[y:y+h, x:x+w]
        
        # 4. Duygu Tahmini
        emotion, confidence = predict_emotion(face_roi)
        
    # 5. Çalma Listelerini Al (Dil bilgisini ilet)
    playlists_data = get_playlists(emotion, language=selected_language) 

    # 6. Sonuç Sayfasına Yönlendir
    return render_template('result.html', data=playlists_data)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)