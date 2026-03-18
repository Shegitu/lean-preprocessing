import re

def tokenize(expr):
    return re.findall(r"[A-Za-z_]+|\d+|[⊢:()\[\]→=.,]", expr)