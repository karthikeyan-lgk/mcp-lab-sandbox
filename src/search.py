def find(recipes, term):
    term = term.lower()
    return [r for r in recipes if term in r.lower()]
