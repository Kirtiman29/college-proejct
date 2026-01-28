import fitz
import os

def create_translated_pdf(original_data, target_lang, output_path):
    from src.models.translator import translate_text
    
    new_doc = fitz.open()
    
    for page_data in original_data:
        # Create page with exact original dimensions
        new_page = new_doc.new_page(width=page_data["width"], height=page_data["height"])
        
        # Ensures the drawing surface is fresh and visible
        new_page.clean_contents()

        for block in page_data["blocks"]:
            if "lines" in block:
                for line in block["lines"]:
                    for span in line["spans"]:
                        original_text = span["text"].strip()
                        if not original_text:
                            continue
                            
                        # Keep numbers as they are to save processing
                        if original_text.isdigit():
                            new_page.insert_text((span["bbox"][0], span["bbox"][1] + span["size"]), original_text)
                            continue
                        
                        translated = translate_text(original_text, target_lang)
                        rect = fitz.Rect(span["bbox"])
                        
                        # Use Unicode-capable font for Hindi
                        font_name = "noto-deva" if target_lang == "hi" else "helv"

                        try:
                            # OPTION 1: HTML Box (Best for Text Shaping/Hindi)
                            if hasattr(new_page, "insert_htmlbox"):
                                css = f"body {{ font-family: sans-serif; font-size: {span['size']}pt; color: black; }}"
                                new_page.insert_htmlbox(rect, translated, css=css)
                            else:
                                # OPTION 2: Textbox with specified Unicode font
                                new_page.insert_textbox(
                                    rect, 
                                    translated, 
                                    fontsize=span["size"],
                                    fontname=font_name,
                                    align=0
                                )
                        except Exception as e:
                            # OPTION 3: Basic text insertion fallback
                            print(f"Drawing Error for '{translated}': {e}")
                            new_page.insert_text((rect.x0, rect.y1 + span["size"]), translated, fontsize=span["size"])

    # Finalize and Save
    if new_doc.page_count > 0:
        # subset_fonts is the MOST IMPORTANT line for fixing blank pages
        new_doc.subset_fonts() 
        new_doc.save(output_path, garbage=3, deflate=True)
        new_doc.close()
    else:
        new_doc.close()





# import fitz
# import os

# BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# FONT_MAP = {
#     "hi": os.path.join(
#         BASE_DIR,
#         "fonts",
#         "Noto_Sans_Devanagari",
#         "static",
#         "NotoSansDevanagari-VariableFont_wdth,wght.ttf", # Exact filename from your sidebar
#     ),
#     "ar": os.path.join(
#         BASE_DIR,
#         "fonts",
#         "Noto_Sans_Arabic",
#         "static",
#         "NotoSansArabic-VariableFont_wdth,wght.ttf", # Exact filename from your sidebar
#     ),
# }

# DEFAULT_FONT = FONT_MAP["ar"]


# def create_translated_pdf(original_data, target_lang, output_path):
#     from src.models.translator import translate_text

#     new_doc = fitz.open()

#     # ✅ ALWAYS VALID NOW
#     font_path = FONT_MAP.get(target_lang, DEFAULT_FONT)

#     if not os.path.exists(font_path):
#         raise FileNotFoundError(f"Unicode font not found at: {font_path}")

#     for page_data in original_data:
#         new_page = new_doc.new_page(
#             width=page_data["width"],
#             height=page_data["height"]
#         )

#         for block in page_data.get("blocks", []):
#             for line in block.get("lines", []):
#                 for span in line.get("spans", []):
#                     text = span["text"].strip()
#                     if not text:
#                         continue

#                     translated = translate_text(text, target_lang)
#                     rect = fitz.Rect(span["bbox"])

#                     try:
#                         new_page.insert_textbox(
#                             rect,
#                             translated,
#                             fontsize=span["size"],
#                             fontfile=font_path,   # 🔥 GUARANTEED VALID
#                             align=0
#                         )
#                     except Exception as e:
#                         print("Draw error:", e)

#     if new_doc.page_count > 0:
#         new_doc.subset_fonts()
#         new_doc.save(output_path, garbage=4, deflate=True)
#         new_doc.close()
#     else:
#         new_doc.close()
