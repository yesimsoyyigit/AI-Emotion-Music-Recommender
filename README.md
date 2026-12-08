# 🎵 AI Emotion-Based Music Recommendation System

**Facial Emotion Recognition & Opposite-Mood Music Recommendation**

A Python-based intelligent music recommendation application that analyzes facial expressions, predicts the user's emotional state, and recommends music playlists corresponding to an opposite mood.

## 📌 About the Project

This project is an AI-powered music recommendation system developed using Python, Flask and OpenCV.

The application captures an image of the user's face through a webcam or image upload, detects the face and predicts the user's emotional state. Based on the predicted emotion, the system recommends music playlists intended to create a contrasting emotional experience.

The project combines computer vision, emotion prediction and personalized music recommendation in an interactive application.

## ✨ Key Features

- **Facial Detection:** Detects faces in images using OpenCV and Haar Cascade.
- **Emotion Recognition:** Analyzes detected facial regions to predict the user's emotional state.
- **Confidence Score:** Provides a confidence score for emotion predictions.
- **Opposite-Mood Music Recommendation:** Recommends playlists based on an emotional state contrasting with the detected emotion.
- **Web Application:** Provides an interactive interface using Flask.
- **Real-Time Camera Support:** Captures webcam images and processes facial expressions.
- **Image Upload:** Supports image-based emotion analysis through the web interface.
- **Multi-Language Support:** Allows users to select a language for music recommendations.
- **Confidence Threshold:** Uses a 70% confidence threshold in the desktop application before triggering a recommendation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Flask | Backend and web application |
| OpenCV | Facial detection and image processing |
| NumPy | Numerical and image array operations |
| Pillow (PIL) | Image processing |
| Base64 | Image data decoding |
| HTML / CSS / JavaScript | Web interface |

## ⚙️ How It Works

The application follows these main steps:

1. **Image Acquisition:** Captures an image through the webcam or receives an uploaded image.
2. **Face Detection:** Detects the largest face in the image using OpenCV Haar Cascade.
3. **Emotion Prediction:** Sends the detected facial region to the emotion prediction module.
4. **Confidence Evaluation:** Evaluates the prediction confidence.
5. **Playlist Selection:** Passes the predicted emotion and selected language to the playlist recommendation module.
6. **Recommendation Display:** Presents the recommended music playlists to the user.

## 🖥️ Application Interfaces

### Home Page

The user can access the image capture and upload interface.

![Home Page](screenshots/homepage.png)

### Emotion Analysis

The application detects the user's face and processes the image to predict an emotional state.

![Emotion Analysis](screenshots/emotion-analysis.png)

### Music Recommendation

Based on the predicted emotion, the system presents music playlist recommendations.

![Music Recommendation](screenshots/music-recommendation.png)

*Note: Replace the screenshot paths with actual project screenshots.*

## 📂 Project Structure

```text
AI-Emotion-Music-Recommender/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── emotion_predict.py
│   ├── playlist_router.py
│   └── camera.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│
└── screenshots/
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yesimsoyyigit/AI-Emotion-Music-Recommender.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Emotion-Music-Recommender
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Web Application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

### 6. Run the Desktop Camera Application

```bash
python main.py
```

Use the following keyboard controls:

- `S`: Trigger music recommendation when prediction confidence is at least 70%.
- `Q`: Exit the application.

## 🔍 Technical Highlights

- Modular Python architecture separating emotion prediction, camera operations and playlist routing.
- Integration of OpenCV with a Flask-based web application.
- Image processing and Base64 image decoding.
- Webcam-based real-time image acquisition.
- Confidence-based recommendation triggering.
- Multi-language playlist routing.

## 🔒 Privacy

Facial images are used as input for emotion analysis. Users should be informed about image processing and consent should be obtained before camera access. No real user images or sensitive personal information should be included in the public repository.

## 👩‍💻 Developer

**Yeşim Soyyiğit**

Management Information Systems | Computer Programming

- GitHub: [yesimsoyyigit](https://github.com/yesimsoyyigit)
- LinkedIn: [Yeşim Soyyiğit](https://linkedin.com/in/yesim-soyyigit)

---

*An AI-powered project combining facial emotion recognition and music recommendation to explore personalized user experiences.*
