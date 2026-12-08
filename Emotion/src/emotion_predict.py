import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Modeli yükle
model = load_model(r'C:\Users\yesim\Emotion\models\emotion_model.h5')
# FER2013 etiketleri
emotion_labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']

def preprocess_face(face):
    """48x48 siyah-beyaz modele uygun yüz hazırlama"""
    gray = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (48, 48))
    normalized = resized / 255.0
    reshaped = np.reshape(normalized, (1, 48, 48, 1))
    return reshaped

def predict_emotion(face):
    """Yüz alır → duygu ve güven döner"""
    img = preprocess_face(face)
    predictions = model.predict(img)
    index = np.argmax(predictions)
    emotion = emotion_labels[index]
    confidence = float(predictions[0][index])
    return emotion, confidence
