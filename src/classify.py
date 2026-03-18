# src/classify.py

def identify_type(token):
    quantifiers = {"∀", "∃"}
    operators = {"=", "→", "+", "-", "*", "/", "≤", "≥"}
    keywords = {"Type"}

    if token in quantifiers:
        return "QUANTIFIER"

    if token in operators:
        return "OPERATOR"

    if token == ":":
        return "TYPE_DECLARATION"

    if token == "⊢":
        return "GOAL"

    if token in keywords:
        return "TYPE_KEYWORD"

    if token.isdigit():
        return "CONSTANT"

    if token and token[0].isupper():
        return "TYPE"

    if token and token[0].islower():
        return "VARIABLE"

    return "UNKNOWN"


def classify(tokens):
    return [{"token": t, "type": identify_type(t)} for t in tokens]