# from transformers import MarianMTModel, MarianTokenizer

# class Translator:
#     def __init__(self, model_name="Helsinki-NLP/opus-mt-en-hi"):
#         """
#         Initializes the model and tokenizer.
#         Default is English to Hindi.
#         """
#         print(f"Initializing model: {model_name}...")
#         self.tokenizer = MarianTokenizer.from_pretrained(model_name)
#         self.model = MarianMTModel.from_pretrained(model_name)
#         print("Model ready.")

#     def translate(self, text):
#         # 1. Tokenize input text
#         # 'pt' returns PyTorch tensors
#         inputs = self.tokenizer(text, return_tensors="pt", padding=True, truncation=True)

#         # 2. Generate translation tokens
#         translated_tokens = self.model.generate(**inputs)

#         # 3. Convert tokens back to words
#         result = self.tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)
        
#         return result[0]



from transformers import MarianMTModel, MarianTokenizer

class Translator:
    def __init__(self, model_name):
        print(f"Initializing model: {model_name}...")
        self.tokenizer = MarianTokenizer.from_pretrained(model_name)
        self.model = MarianMTModel.from_pretrained(model_name)
        print(f"Model {model_name} is ready.")

    def translate(self, text):
        inputs = self.tokenizer(text, return_tensors="pt", padding=True, truncation=True)
        translated_tokens = self.model.generate(**inputs)
        result = self.tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)
        return result[0]