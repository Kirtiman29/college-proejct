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
#         action = request.form.get("action", "")

#         if text:
#             # Always detect language
#             detected_language = detect_language(text)
            
#             # Only translate if action is "translate"
#             if action == "translate":
#                 model_id = request.form.get("model_name", DEFAULT_MODEL)
                
#                 if model_id not in models_cache:
#                     models_cache[model_id] = Translator(model_id)
                
#                 translated_text = models_cache[model_id].translate(text)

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
#     action = data.get("action", "translate")
#     model_id = data.get("model_name", DEFAULT_MODEL)

#     try:
#         # Always detect language
#         detected_language = detect_language(source_text)
        
#         response_data = {
#             "status": "success",
#             "data": {
#                 "original": source_text,
#                 "detected_language": detected_language
#             }
#         }
        
#         # Only translate if action is "translate"
#         if action == "translate":
#             if model_id not in models_cache:
#                 models_cache[model_id] = Translator(model_id)
            
#             translated_text = models_cache[model_id].translate(source_text)
#             response_data["data"]["translated"] = translated_text
        
#         return jsonify(response_data), 200

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500

# # ------------------ RUN SERVER ------------------
# if __name__ == "__main__":
#     print("🚀 Starting Flask Server...")
#     app.run(host="0.0.0.0", port=5000, debug=True)










import os
import re
import uuid
import pickle

from flask import (
    Flask,
    request,
    jsonify,
    send_file,
    send_from_directory,
    render_template
)
from flask_cors import CORS
from werkzeug.utils import secure_filename

# ------------------ LOCAL IMPORTS ------------------
from translator import Translator                       # Text translation (HF)
from src.processor.extractor import get_pdf_blocks      # PDF extractor
from src.processor.generator import create_translated_pdf  # PDF generator

# ------------------ APP INIT ------------------
app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)

# ------------------ CONFIG ------------------
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
ALLOWED_EXTENSIONS = {"pdf"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["OUTPUT_FOLDER"] = OUTPUT_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE

# ------------------ LANGUAGE MAP ------------------
LANGUAGES = {
    "Spanish": "es",
    "French": "fr",
    "Hindi": "hi",
    "German": "de",
    "Arabic": "ar"
}

# ------------------ MODEL CACHE ------------------
models_cache = {}
DEFAULT_MODEL = "Helsinki-NLP/opus-mt-en-hi"
models_cache[DEFAULT_MODEL] = Translator(DEFAULT_MODEL)

# ------------------ LOAD LANGUAGE DETECTOR ------------------
model = pickle.load(open("language_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# ------------------ UTILS ------------------
def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\u0900-\u097F\u0B80-\u0BFF\u0E00-\u0E7F]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def detect_language(text):
    clean_text = preprocess_text(text)
    vector = vectorizer.transform([clean_text])
    return model.predict(vector)[0]

# ------------------ UI ROUTES ------------------
@app.route("/", methods=["GET", "POST"])
def index():
    detected_language = ""
    translated_text = ""

    if request.method == "POST":
        text = request.form.get("text", "")
        action = request.form.get("action", "")

        if text:
            detected_language = detect_language(text)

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

# ------------------ TEXT TRANSLATION API ------------------
@app.route("/api/text/translate", methods=["POST"])
def translate_text():
    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    source_text = data["text"]
    action = data.get("action", "translate")
    model_id = data.get("model_name", DEFAULT_MODEL)

    try:
        detected_language = detect_language(source_text)

        response = {
            "status": "success",
            "data": {
                "original": source_text,
                "detected_language": detected_language,
            },
        }

        if action == "translate":
            if model_id not in models_cache:
                models_cache[model_id] = Translator(model_id)

            response["data"]["translated"] = models_cache[model_id].translate(source_text)

        return jsonify(response), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ------------------ PDF TRANSLATION ------------------
@app.route("/api/pdf/translate", methods=["POST"])
def translate_pdf():
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]
    target_language = request.form.get("targetLanguage")

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Only PDF files allowed"}), 400

    if target_language not in LANGUAGES.values():
        return jsonify({"error": "Invalid target language"}), 400

    file_id = str(uuid.uuid4())
    input_path = os.path.join(UPLOAD_FOLDER, f"{file_id}_input.pdf")
    output_path = os.path.join(OUTPUT_FOLDER, f"{file_id}_output.pdf")

    try:
        file.save(input_path)

        pdf_data = get_pdf_blocks(input_path)
        create_translated_pdf(pdf_data, target_language, output_path)

        return jsonify({
            "success": True,
            "fileId": file_id,
            "downloadUrl": f"/download/{file_id}"
        }), 200

    except Exception as e:
        if os.path.exists(input_path):
            os.remove(input_path)
        if os.path.exists(output_path):
            os.remove(output_path)
        return jsonify({"error": str(e)}), 500


# @app.route("/api/pdf/translate", methods=["POST"])
# def translate_pdf():
#     try:
#         if "file" not in request.files:
#             return jsonify({"error": "No file provided"}), 400

#         file = request.files["file"]
#         target_language = request.form.get("targetLanguage")

#         print("📄 File received:", file.filename)
#         print("🌍 Target language:", target_language)

#         file_id = str(uuid.uuid4())
#         input_path = os.path.join(UPLOAD_FOLDER, f"{file_id}_input.pdf")
#         output_path = os.path.join(OUTPUT_FOLDER, f"{file_id}_output.pdf")

#         file.save(input_path)
#         print("✅ PDF saved:", input_path)

#         pdf_data = get_pdf_blocks(input_path)
#         print("✅ PDF blocks extracted")

#         create_translated_pdf(pdf_data, target_language, output_path)
#         print("✅ Translated PDF created")

#         return jsonify({
#             "success": True,
#             "fileId": file_id,
#             "downloadUrl": f"/download/{file_id}"
#         }), 200

#     except Exception as e:
#         import traceback
#         traceback.print_exc()   # 🔥 THIS LINE
#         return jsonify({"error": str(e)}), 500


# ------------------ DOWNLOAD ------------------
@app.route("/download/<file_id>")
def download(file_id):
    output_path = os.path.join(OUTPUT_FOLDER, f"{file_id}_output.pdf")

    if not os.path.exists(output_path):
        return jsonify({"error": "File not found"}), 404

    return send_file(
        output_path,
        as_attachment=True,
        download_name=f"translated_{file_id}.pdf",
        mimetype="application/pdf",
    )

# ------------------ META ROUTES ------------------
@app.route("/api/languages", methods=["GET"])
def get_languages():
    return jsonify({
        "languages": [
            {"name": "Spanish", "code": "es", "native": "Español"},
            {"name": "French", "code": "fr", "native": "Français"},
            {"name": "Hindi", "code": "hi", "native": "हिन्दी"},
            {"name": "German", "code": "de", "native": "Deutsch"},
            {"name": "Arabic", "code": "ar", "native": "العربية"},
        ]
    }), 200

@app.route("/api/health")
def health():
    return jsonify({"status": "healthy"}), 200

# ------------------ ERROR HANDLERS ------------------
@app.errorhandler(413)
def file_too_large(e):
    return jsonify({"error": "File too large (50MB max)"}), 413

# ------------------ RUN ------------------
if __name__ == "__main__":
    print("🚀 Unified Translation Server Running...")
    # app.run(host="0.0.0.0", port=5000, debug=True)
    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)

