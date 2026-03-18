def normalize(tokens):
    return ["VAR" if t["type"] == "VARIABLE" else t["token"] for t in tokens]