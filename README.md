# Final project

Emotion Detection web application built with Python, Flask, and the IBM Watson
NLP Emotion Predict API for the IBM Skills Network final project.

## Project structure

- `EmotionDetection/__init__.py` — exposes the `emotion_detector` function.
- `EmotionDetection/emotion_detection.py` — sends text to the Watson NLP
  Emotion Predict service and returns the emotion scores and dominant emotion.
- `server.py` — Flask web server that renders the interface and serves the
  `/emotionDetector` endpoint.
- `test_emotion_detection.py` — unit tests for the dominant emotion results.
- `templates/index.html`, `static/mywebscript.js` — provided web interface.

## Run

```bash
python3 -m pip install requests flask
python3 server.py
```

Then open `http://localhost:5000`.
