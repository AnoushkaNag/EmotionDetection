"""Flask server for the Emotion Detection web application.

Deploys the EmotionDetection package as a web application that
analyzes the emotions expressed in user-provided text using the
Watson NLP EmotionPredict service.
"""

from flask import Flask, render_template, request

from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def emo_detector():
    """Analyze the emotions in the text provided by the user.

    Reads the 'textToAnalyze' query parameter, runs emotion detection
    on it, and returns a formatted string describing the emotion
    scores and the dominant emotion. Returns an error message if the
    text is invalid.

    Returns:
        str: The formatted analysis result or an error message.
    """
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    """Render the main application page.

    Returns:
        str: The rendered index.html template.
    """
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
