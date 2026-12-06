import requests, json

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    myobj = { "raw_document": { "text": text_to_analyze } }
    response = requests.post(url, json=myobj, headers=header)

    if response.status_code == 400:
        return {"anger": None, "joy": None, "sadness": None, "fear": None, "disgust": None, "dominant_emotion": None}
    response = response.text
    formatted_response = json.loads(response)
    emotion = formatted_response["emotionPredictions"][0]
    new_dic = emotion.get('emotion')
    max_score = max(new_dic, key=new_dic.get)
    new_dic['dominant_emotion'] = max_score 

    return new_dic