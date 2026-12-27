import re

def clean(text):
    """تنضيف النص العربي والإنجليزي"""
    text = str(text)[:3000].lower()
    text = re.sub(r'[\u064B-\u0652\u0640]', '', text)   # التشكيل والتطويل
    text = re.sub(r'[أإآ]', 'ا', text)
    text = re.sub(r'http\S+|www\.\S+', ' url ', text)
    return re.sub(r'\s+', ' ', text).strip()

def is_arabic(text):
    return bool(re.search(r'[\u0600-\u06FF]', str(text)))
