import re

positive_words = ["good", "great", "happy", "love", "excellent", "amazing"]
negative_words = ["bad", "sad", "angry", "terrible", "hate", "awful"]

def predict_sentiment(text):
    text = text.lower()
    pos_count = sum(1 for w in positive_words if w in text)
    neg_count = sum(1 for w in negative_words if w in text)

    if pos_count > neg_count:
        label = "positif"
        score = round(pos_count / (pos_count + neg_count + 1), 2)
    elif neg_count > pos_count:
        label = "negatif"
        score = round(neg_count / (pos_count + neg_count + 1), 2)
    else:
        label = "netral"
        score = 0.5

    return label, score
