def normalize_tag(text):
    cleaned = text.strip().lower()
    if not cleaned:
        raise ValueError("Tag must not be empty")
    return cleaned