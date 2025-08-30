import cv2
import pytesseract
import pyttsx3
import time
from PIL import Image

pipeline = pyttsx3.init()

def perform_ocr_and_tts(image_path):

    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Error: Unable to load the image at {image_path}")
        return

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    pil_image = Image.fromarray(gray)
    text = pytesseract.image_to_string(pil_image)
    
    if text.strip():
        print(f"Extracted Text: {text}")
      
        pipeline.say(text)
        pipeline.runAndWait()
    else:
        print("No text detected in the image.")


input_image_path = "img.png"

print("OCR and TTS pipeline started.")
perform_ocr_and_tts(input_image_path)
print("OCR and TTS pipeline finished.")