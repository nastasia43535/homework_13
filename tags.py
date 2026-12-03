def normalize_tag(text):
    result = text.strip().lower()
    if not result:
        raise ValueError("tag must not be empty")
    return result