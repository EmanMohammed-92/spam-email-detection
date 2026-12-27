from pathlib import Path
import joblib
from .preprocess import is_arabic

bundle = joblib.load(Path(__file__).parent / "spam_model.pkl")

def inference(text):
    """بترجع (التصنيف, نسبة الثقة). التصنيف None لو اللغة مش مدعومة."""
    if is_arabic(text) and "ar" not in bundle["languages"]:
        return None, 0.0
    spam = bundle["model"].predict_proba([text])[0][1]
    return ("Spam", spam) if spam >= 0.5 else ("Ham", 1 - spam)
