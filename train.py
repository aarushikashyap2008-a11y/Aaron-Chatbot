import os
import pickle
import json

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
#load datset
with open("intents.json", "r") as file:
    data = json.load(file)
print(data)

tags=[]
patterns=[]
#extract patterns and tags
for intent in data["intents"]:
    for pattern in intent["patterns"]:
        patterns.append(pattern)
        tags.append(intent["tag"])
print("ToatlaPatterns:",patterns[:10])
print("Number of patterns:",len(patterns))
print("Total Tags:",len(str(tags)))
#convert text to numbers
vectorizer=TfidfVectorizer()
X=vectorizer.fit_transform(patterns)

#convert tags to labels
encoder=LabelEncoder()
y=encoder.fit_transform(tags)

#Train model
model=LogisticRegression(max_iter=1000)
model.fit(X,y)

#save files
pickle.dump(model,open("Chatbot_model.pkl","wb"))
pickle.dump(vectorizer,open("vectorizer.pkl","wb"))
pickle.dump(encoder,open("encoder.pkl","wb"))

print("Model Trained Successfully")
