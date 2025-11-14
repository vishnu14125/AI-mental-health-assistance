from transformers import pipeline
import warnings
import random

warnings.filterwarnings("ignore")

# Load model
text_classifier = pipeline(
    "text-classification",
    model="bhadresh-savani/distilbert-base-uncased-go-emotion",
    top_k=None
)

def get_initial_analysis(text):
    predictions = text_classifier(text)
    top_prediction = predictions[0][0]
    return {"emotion": top_prediction['label'].lower(),
            "confidence": top_prediction['score']}

def provide_assistance(emotion):
    emotion = emotion.lower()
    assistance_map = {
        "sadness": [
            "Try grounding: name 5 things you see.",
            "Short breathing exercise: in 4, hold 4, out 6.",
            "Write your feelings on paper."
        ],
        "anger": [
            "Count slowly to 10 before reacting.",
            "Go for a walk or do a short exercise.",
            "Focus on one small positive action."
        ],
        "fear": [
            "5-4-3-2-1 grounding technique.",
            "Remind yourself: 'This feeling is temporary'.",
            "Listen to calming music."
        ],
        "joy": [
            "Share your positive energy with someone.",
            "Journal your happy moment.",
            "Celebrate the little things!"
        ]
    }
    return random.choice(assistance_map.get(emotion, ["Acknowledging your feelings is a good first step."]))
    
def get_empathetic_reply(emotion):
    emotion = emotion.lower()
    if emotion in ["sadness", "grief", "disappointment", "sad"]:
        return "I'm really sorry to hear this. Your feelings are valid."
    elif emotion in ["anger", "disgust", "annoyance", "angry"]:
        return "It sounds like you're feeling angry. That can be tough."
    elif emotion in ["joy", "amusement", "optimism", "love", "excitement", "happy"]:
        return "That's wonderful! It's great that you're feeling positive."
    elif emotion in ["fear", "nervousness", "remorse", "fearful"]:
        return "It sounds like you're feeling scared or nervous. Remember to breathe."
    else:
        return "Thank you for sharing that with me."