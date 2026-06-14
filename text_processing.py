import re

FILLER_WORDS_PATTERN = r"\b(e+h+|o sea|m+m+)\b"


def normalize_text(text: str) -> str:
    text = re.sub(FILLER_WORDS_PATTERN, "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()
