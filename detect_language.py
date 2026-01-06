import pickle
import re

# -----------------------------
# Load Saved Model
# -----------------------------
model = pickle.load(open("language_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# -----------------------------
# Preprocessing Function
# -----------------------------
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\u0900-\u097F\u0B80-\u0BFF\u0E00-\u0E7F]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

# -----------------------------
# Detect Language Function
# -----------------------------
def detect_language(text):
    text = preprocess_text(text)
    vector = vectorizer.transform([text])
    prediction = model.predict(vector)
    return prediction[0]

# -----------------------------
# User Input
# -----------------------------
if __name__ == "__main__":
    user_text = input("Enter text: ")
    result = detect_language(user_text)
    print("Detected Language:", result)
