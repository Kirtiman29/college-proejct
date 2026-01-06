from deep_translator import GoogleTranslator

def translate_text(text, target_lang='es'):
    """Translates text to the target language."""
    if not text.strip():
        return text
    try:
        # Note: Large blocks might need chunking for API limits
        return GoogleTranslator(source='auto', target=target_lang).translate(text)
    except Exception as e:
        print(f"Translation error: {e}")
        return text