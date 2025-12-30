import cv2
from PIL import Image
import re

try:
    import pytesseract
    PYTESSERACT_AVAILABLE = True
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
except (ImportError, Exception):
    PYTESSERACT_AVAILABLE = False
    print("⚠️  pytesseract/Tesseract not available. OCR will return mock text.")

def extract_text(image_path):
    """Extract text from image. Returns mock data if OCR unavailable."""
    if not PYTESSERACT_AVAILABLE:
        return "[AADHAAR_SAMPLE_TEXT] 123456789012 DOB: 15/05/1990"
    
    img = cv2.imread(image_path)
    if img is None:
        return ""

    try:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)
    except Exception as e:
        return f"[OCR_ERROR: {str(e)}]"
    
    return text


