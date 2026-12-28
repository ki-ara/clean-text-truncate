"""Sentence- and word-boundary-safe text truncation (zero external dependencies)."""
from __future__ import annotations

DEFAULT_TRAILING_STOPWORDS = frozenset({
    # German
    "der", "die", "das", "den", "dem", "des", "ein", "eine", "einem", "einen", "einer", "eines",
    "er", "sie", "es", "wir", "ihr", "sein", "seine", "seinen", "seinem", "seiner", "ihre", "ihren",
    "und", "oder", "aber", "doch", "sowie", "mit", "für", "von", "vom", "zu", "zum", "zur",
    "in", "im", "am", "an", "auf", "aus", "bei", "nach", "über", "unter", "durch", "als", "dass",
    # English
    "the", "a", "an", "of", "to", "in", "on", "for", "and", "or", "with", "by", "as", "that",
    "he", "she", "it", "we", "they", "his", "her", "their", "its",
})


def truncate_clean(
    text: str,
    max_length: int,
    *,
    ellipsis: str = "…",
    sentence_min_ratio: float = 0.50,
    trailing_stopwords: frozenset[str] = DEFAULT_TRAILING_STOPWORDS,
) -> str:
    """Truncate text without cutting mid-word or leaving dangling articles/pronouns.

    Prefers ending at a complete sentence boundary (. ! ?) when one appears at or
    after `sentence_min_ratio` of `max_length`. Otherwise cuts at the last whitespace
    boundary, removes trailing punctuation and dangling stopwords, and appends `ellipsis`.
    """
    if max_length < 1:
        raise ValueError("max_length must be >= 1")
    normalized = " ".join(str(text or "").split()).strip()
    if len(normalized) <= max_length:
        return normalized

    head = normalized[:max_length]
    min_pos = int(max_length * sentence_min_ratio)
    for punct in (". ", "! ", "? ", ".", "!", "?"):
        pos = head.rfind(punct)
        if pos >= min_pos:
            return head[: pos + 1].strip()

    cut = head.rfind(" ")
    base = head[:cut] if cut >= int(max_length * 0.45) else head
    base = base.rstrip(" ,;:-–—/")
    words = base.split()
    while len(words) > 3 and words[-1].lower().strip(".,;:-–—'\"„“") in trailing_stopwords:
        words.pop()
    base = " ".join(words).rstrip(" ,;:-–—/")
    return f"{base}{ellipsis}"
