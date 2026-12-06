'''Flask web server for emotion detector'''
from flask import Flask, request, render_template
from EmotionDetection import emotion_detector
import json

server = Flask('EMOTION DETECTOR')

@server.route('/')              
def render_index_page():
    '''Render application home page'''
    return render_template('index.html')

@server.route('/emotionDetector')
def emo_detector():
    '''analyze text and submit it's emotion'''
    text_to_analyze = request.args.get('textToAnalyze')
    response_server = emotion_detector(text_to_analyze)

    if response_server["dominant_emotion"] is None:
        return {"Message": "Invalid text! Please try again!"}
    
    return (
        f"For the given statement, the system response is "
        f"'anger': {response_server['anger']}, 'disgust': {response_server['disgust']}, "
        f"'fear': {response_server['fear']}, 'joy': {response_server['joy']} and "
        f"'sadness': {response_server['sadness']}. "
        f"The dominant emotion is {response_server['dominant_emotion']}."
    )

if __name__ == "__main__":
    server.run(host="0.0.0.0", port=5000)