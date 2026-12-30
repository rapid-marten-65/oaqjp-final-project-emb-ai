"""
Flask server for the Emotion Detection web application.
"""

from flask import Flask, render_template, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/")
def render_index_page():
    """Render the main page of the Emotion Detection application."""
    return render_template("index.html")


@app.route("/emotionDetector")
def sent_analyzer():
    """Analyze the requested text and return the formatted emotion response."""
    text_to_analyze = request.args.get("textToAnalyze")

    if text_to_analyze is None:
        text_to_analyze = ""

    emotion_scores = emotion_detector(text_to_analyze)

    if emotion_scores["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        f"'anger': {emotion_scores['anger']}, "
        f"'disgust': {emotion_scores['disgust']}, "
        f"'fear': {emotion_scores['fear']}, "
        f"'joy': {emotion_scores['joy']} and "
        f"'sadness': {emotion_scores['sadness']}. "
        f"The dominant emotion is {emotion_scores['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
