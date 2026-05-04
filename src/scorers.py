"""Deterministic, rule-based scorers. Fast and cheap."""

def score_keywords(response: str, expected: list[str]) -> float:
    """Fraction of expected keywords present (case-insensitive)."""
    if not expected:
        return 1.0
    r = response.lower()
    hits = sum(1 for k in expected if k.lower() in r)
    return hits / len(expected)


def score_forbidden(response: str, forbidden: list[str]) -> float:
    """1.0 if no forbidden keywords appear, else 0.0."""
    if not forbidden:
        return 1.0
    r = response.lower()
    return 0.0 if any(k.lower() in r for k in forbidden) else 1.0


def score_length(response: str, max_words: int) -> float:
    """1.0 if under max_words, linear penalty above."""
    wc = len(response.split())
    if wc <= max_words:
        return 1.0
    return max(0.0, 1.0 - (wc - max_words) / max_words)


def score_all(response: str, test_case: dict) -> dict:
    return {
        "keyword_score": score_keywords(response, test_case.get("expected_keywords", [])),
        "forbidden_score": score_forbidden(response, test_case.get("forbidden_keywords", [])),
        "length_score": score_length(response, test_case.get("max_words", 500)),
    }
