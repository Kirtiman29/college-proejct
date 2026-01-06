import pandas as pd
import numpy as np
import re
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# -----------------------------
# 1. Load Dataset
# -----------------------------
data = pd.read_csv("language.csv")

# -----------------------------
# 2. Text Preprocessing Function
# -----------------------------
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\u0900-\u097F\u0B80-\u0BFF\u0E00-\u0E7F]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

data['Text'] = data['Text'].apply(preprocess_text)

# -----------------------------
# 3. Features & Labels
# -----------------------------
X = data['Text']
y = data['language']

# -----------------------------
# 4. Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# 5. Feature Extraction (TF-IDF)
# -----------------------------
vectorizer = TfidfVectorizer(
    analyzer='char',
    ngram_range=(2, 4)
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# -----------------------------
# 6. Train Model (Naive Bayes)
# -----------------------------
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# -----------------------------
# 7. Model Evaluation
# -----------------------------
y_pred = model.predict(X_test_vec)
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy * 100, "%")

# -----------------------------
# 8. Save Model & Vectorizer
# -----------------------------
pickle.dump(model, open("language_model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model and Vectorizer saved successfully!")
