# import os
# import re
# import pickle

# from flask import Flask, request, jsonify, send_from_directory, render_template
# from flask_cors import CORS

# from translator import Translator  # your HuggingFace wrapper

# # ------------------ APP INIT ------------------
# app = Flask(__name__, static_folder="static", template_folder="templates")
# CORS(app)

# # ------------------ TRANSLATION MODELS CACHE ------------------
# models_cache = {}

# DEFAULT_MODEL = "Helsinki-NLP/opus-mt-en-hi"
# models_cache[DEFAULT_MODEL] = Translator(DEFAULT_MODEL)

# # ------------------ LOAD LANGUAGE DETECTION MODEL ------------------
# model = pickle.load(open("language_model.pkl", "rb"))
# vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# # ------------------ UTILS ------------------
# def preprocess_text(text):
#     text = text.lower()
#     text = re.sub(
#         r"[^a-zA-Z\u0900-\u097F\u0B80-\u0BFF\u0E00-\u0E7F]", " ", text
#     )
#     text = re.sub(r"\s+", " ", text)
#     return text.strip()

# def detect_language(text):
#     clean_text = preprocess_text(text)
#     vector = vectorizer.transform([clean_text])
#     return model.predict(vector)[0]

# # ------------------ ROUTES ------------------

# # UI Page
# @app.route("/", methods=["GET", "POST"])
# def index():
#     detected_language = ""
#     translated_text = ""

#     if request.method == "POST":
#         text = request.form.get("text", "")
#         model_id = request.form.get("model_name", DEFAULT_MODEL)

#         if text:
#             detected_language = detect_language(text)

#             if model_id not in models_cache:
#                 models_cache[model_id] = Translator(model_id)

#             translated_text = models_cache[model_id].translate(text)

#     return render_template(
#         "index.html",
#         detected_language=detected_language,
#         translated_text=translated_text,
#     )

# # Translation API
# @app.route("/translate", methods=["POST"])
# def handle_translation():
#     data = request.get_json()

#     if not data or "text" not in data:
#         return jsonify({"error": "No text provided"}), 400

#     source_text = data["text"]
#     model_id = data.get("model_name", DEFAULT_MODEL)

#     try:
#         if model_id not in models_cache:
#             models_cache[model_id] = Translator(model_id)

#         translated_text = models_cache[model_id].translate(source_text)
#         detected_language = detect_language(source_text)

#         return jsonify({
#             "status": "success",
#             "data": {
#                 "original": source_text,
#                 "detected_language": detected_language,
#                 "translated": translated_text
#             }
#         }), 200

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500

# # ------------------ RUN SERVER ------------------
# if __name__ == "__main__":
#     print("🚀 Starting Flask Server...")
#     app.run(host="0.0.0.0", port=5000, debug=True)




import os
import re
import pickle

from flask import Flask, request, jsonify, send_from_directory, render_template
from flask_cors import CORS

from translator import Translator  # your HuggingFace wrapper

# ------------------ APP INIT ------------------
app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)

# ------------------ TRANSLATION MODELS CACHE ------------------
models_cache = {}

DEFAULT_MODEL = "Helsinki-NLP/opus-mt-en-hi"
models_cache[DEFAULT_MODEL] = Translator(DEFAULT_MODEL)

# ------------------ LOAD LANGUAGE DETECTION MODEL ------------------
model = pickle.load(open("language_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# ------------------ UTILS ------------------
def preprocess_text(text):
    text = text.lower()
    text = re.sub(
        r"[^a-zA-Z\u0900-\u097F\u0B80-\u0BFF\u0E00-\u0E7F]", " ", text
    )
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def detect_language(text):
    clean_text = preprocess_text(text)
    vector = vectorizer.transform([clean_text])
    return model.predict(vector)[0]

# ------------------ ROUTES ------------------

# UI Page
@app.route("/", methods=["GET", "POST"])
def index():
    detected_language = ""
    translated_text = ""

    if request.method == "POST":
        text = request.form.get("text", "")
        action = request.form.get("action", "")

        if text:
            # Always detect language
            detected_language = detect_language(text)
            
            # Only translate if action is "translate"
            if action == "translate":
                model_id = request.form.get("model_name", DEFAULT_MODEL)
                
                if model_id not in models_cache:
                    models_cache[model_id] = Translator(model_id)
                
                translated_text = models_cache[model_id].translate(text)

    return render_template(
        "index.html",
        detected_language=detected_language,
        translated_text=translated_text,
    )

# Translation API
@app.route("/translate", methods=["POST"])
def handle_translation():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    source_text = data["text"]
    action = data.get("action", "translate")
    model_id = data.get("model_name", DEFAULT_MODEL)

    try:
        # Always detect language
        detected_language = detect_language(source_text)
        
        response_data = {
            "status": "success",
            "data": {
                "original": source_text,
                "detected_language": detected_language
            }
        }
        
        # Only translate if action is "translate"
        if action == "translate":
            if model_id not in models_cache:
                models_cache[model_id] = Translator(model_id)
            
            translated_text = models_cache[model_id].translate(source_text)
            response_data["data"]["translated"] = translated_text
        
        return jsonify(response_data), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ------------------ RUN SERVER ------------------
if __name__ == "__main__":
    print("🚀 Starting Flask Server...")
    app.run(host="0.0.0.0", port=5000, debug=True)