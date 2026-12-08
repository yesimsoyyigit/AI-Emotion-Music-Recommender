import urllib.parse

# --- 1. DUYGU ETİKETİ ÇEVİRİ HARİTASI ---
TRANSLATION_MAP = {
    "Happy": {
        "Uluslararası": "Happy Feel Good Hits",
        "Türkçe": "Mutlu Enerjik Şarkılar",
        "İngilizce": "Happy Pop Songs",
        "Fransızca": "Chansons joyeuses entraînantes",
        "Almanca": "Fröhliche Gute Laune Hits",
        "Rusça": "Веселые хиты для хорошего настроения",
        "Korece": "행복하고 경쾌한 노래" 
    },
    "Sad": {
        "Uluslararası": "Sad Emotional Songs",
        "Türkçe": "Hüzünlü Duygusal Şarkılar",
        "İngilizce": "Sad Emotional Songs",
        "Fransızca": "Chansons tristes et émotionnelles",
        "Almanca": "Traurige emotionale Lieder",
        "Rusça": "Грустные эмоциональные песни",
        "Korece": "슬프고 감성적인 노래"
    },
    "Neutral": {
        "Uluslararası": "Relaxing Background Music",
        "Türkçe": "Rahatlatıcı Arka Plan Müziği",
        "İngilizce": "Focus Background Music",
        "Fransızca": "Musique de fond relaxante",
        "Almanca": "Entspannende Hintergrundmusik",
        "Rusça": "Расслабляющая фоновая музыка",
        "Korece": "편안한 배경 음악"
    },
    "Fear": {
        "Uluslararası": "Calm Down Music",
        "Türkçe": "Sakinleştirici Müzik",
        "İngilizce": "Calm Down Music",
        "Fransızca": "Musique pour se calmer",
        "Almanca": "Beruhigende Musik",
        "Rusça": "Музыка для успокоения",
        "Korece": "마음을 진정시키는 음악"
    },
    "Angry": {
        "Uluslararası": "Intense Workout Rock",
        "Türkçe": "Agresif Rock Şarkıları",
        "İngilizce": "Intense Workout Rock",
        "Fransızca": "Rock intense pour entraînement",
        "Almanca": "Intensiver Workout Rock",
        "Rusça": "Интенсивный рок для тренировок",
        "Korece": "격렬한 운동 락"
    },
    "Disgust": {
        "Uluslararası": "Chill Lofi Beats",
        "Türkçe": "Rahatlatıcı Lofi Müzik",
        "İngilizce": "Chill Lofi Beats",
        "Fransızca": "Musique Lofi relaxante",
        "Almanca": "Chill Lofi Beats",
        "Rusça": "Расслабляющие Lo-fi биты",
        "Korece": "편안한 로파이 비트"
    },
    "Surprise": {
        "Uluslararası": "Uplifting Pop Songs",
        "Türkçe": "Enerji Veren Pop Şarkıları",
        "İngilizce": "Uplifting Pop Songs",
        "Fransızca": "Chansons pop entraînantes",
        "Almanca": "Aufmunternde Popsongs",
        "Rusça": "Вдохновляющие поп-песни",
        "Korece": "활력을 주는 팝송"
    }
}

EMOTION_LABELS_TR = {
    "Mutlu": "Happy", "Üzgün": "Sad", "Nötr": "Neutral", 
    "Korku": "Fear", "Kızgın": "Angry", "İğrenme": "Disgust", 
    "Şaşkınlık": "Surprise", "Yüz Bulunamadı": "Neutral"
}


def get_playlists(emotion_label: str, language: str):
    """
    Verilen duygu etiketine ve dile göre YouTube ve Spotify URL'lerini döndürür.
    """
    
    english_emotion_key = EMOTION_LABELS_TR.get(emotion_label, emotion_label)
    
    if english_emotion_key not in TRANSLATION_MAP:
        english_emotion_key = "Neutral"

    translation_dict = TRANSLATION_MAP.get(english_emotion_key, TRANSLATION_MAP["Neutral"])
    full_query = translation_dict.get(language, translation_dict["Uluslararası"])

    # --- YOUTUBE URL OLUŞTURMA ---
    youtube_query = f"{full_query} playlist"
    encoded_youtube_query = urllib.parse.quote_plus(youtube_query)
    youtube_url = f"https://www.youtube.com/results?search_query={encoded_youtube_query}&sp=EgIQAw%253D%253D" 
    
    # --- SPOTIFY URL OLUŞTURMA ---
    spotify_query = f"{full_query} playlist"
    encoded_spotify_query = urllib.parse.quote_plus(spotify_query)
    
    # Sadece web URL'si kullanıyoruz - doğrudan Spotify web aramasına yönlendir
    spotify_web_url = f"https://open.spotify.com/search/{encoded_spotify_query}"
    
    # Alternatif olarak Google arama yerine direk Spotify linki
    # spotify_web_url = f"https://open.spotify.com/search/{encoded_spotify_query}"

    # Duygu tahminini ve URL'leri döndür
    return {
        "emotion": emotion_label,
        "youtube_url": youtube_url,
        "spotify_url": spotify_web_url,  # Sadece web URL'si
    }