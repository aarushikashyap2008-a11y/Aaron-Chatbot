import json
import pickle
import random
from google import genai

#gemini API
from config import API_KEY

client=genai.Client(api_key=API_KEY)
#load dataset
with open("intents.json","r",encoding="utf-8")as file:
    data=json.load(file)
#load trained files
model=pickle.load(open("Chatbot_model.pkl","rb"))
vectorizer=pickle.load(open("vectorizer.pkl","rb"))
encoder=pickle.load(open("encoder.pkl","rb"))

def ask_gemini(question):
    try:
        response=client.models.generate_content(model="gemini-2.5-flash",contents=question)
        return response.text
    except Exception as e:
        return f"Gemini Error: {e}"



    #chatbot function
def get_response(user_input):
    for intent in data["intents"]:
        for pattern in intent["patterns"]:
            if user_input.lower().strip()==pattern.lower().strip():
                return random.choice(intent["responses"])
# Use Gemini for long questions
    if len(user_input.split()) > 3:
        return ask_gemini(user_input)

    X_test=vectorizer.transform([user_input])
    probabilities=model.predict_proba(X_test)
    confidence=max(probabilities[0])
    print("Confidence:",confidence)
     #predict intent
    prediction=model.predict(X_test)
    tag=encoder.inverse_transform(prediction)[0]
    #if confidence is low->Gemini
    if confidence>=0.08:
        for intent in data["intents"]:
            if intent["tag"]==tag:
                return random.choice(intent["responses"])
    return ask_gemini(user_input)
            
                
    
