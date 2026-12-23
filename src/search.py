import unicodedata


def _fold(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()


def find(recipes, term):
    term = _fold(term)
    return [r for r in recipes if term in _fold(r)]
