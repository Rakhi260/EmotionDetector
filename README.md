# AI Face Analysis System

An AI-powered Face Analysis System that uses Computer Vision and Deep Learning to analyze facial expressions and estimate facial attributes through an interactive web application.

The application provides a webcam-based interface with a Python backend for processing facial images and displaying analysis results.

## Features

- **Emotion Detection:** Identifies facial expressions and predicts emotional states.
- **Age Detection:** Estimates the age of detected faces.
- **Gender Detection:** Predicts gender based on facial image analysis.
- **Webcam Integration:** Captures facial images through a webcam interface.
- **Interactive Web Interface:** Displays facial analysis results through a browser-based application.
- **Backend Processing:** Uses FastAPI to handle image processing and application requests.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Computer Vision | OpenCV |
| Frontend | HTML, CSS, JavaScript |
| AI/ML | Deep Learning, Facial Analysis |

## Project Structure

```text
EmotionDetector/
│
├── app.py
├── Requirements.txt
├── Procedure.txt
├── face.jpg
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── scripts.js
│
├── templates/
│   └── index.html
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Rakhi260/EmotionDetector.git
```

### 2. Navigate to the Project Directory

```bash
cd EmotionDetector
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r Requirements.txt
```

### 6. Run the Application

If the FastAPI application instance in `app.py` is named `app`, run:

```bash
uvicorn app:app --reload
```

Open the application in your browser using the local URL displayed in the terminal.

## How It Works

1. The user accesses the application through the web interface.
2. The webcam captures a facial image.
3. The captured image is sent to the Python backend.
4. The backend processes the image and performs facial analysis.
5. The application displays the predicted results on the interface.

## Future Enhancements

- Improve model accuracy and robustness across different lighting conditions.
- Add support for multiple face detection.
- Optimize real-time processing performance.
- Improve model evaluation and testing across diverse datasets.
- Enhance the user interface and visualization of results.

## Applications

- Human-computer interaction
- Emotion-aware interfaces
- Interactive computer vision applications
- AI-based facial analysis systems

---

