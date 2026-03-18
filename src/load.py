import json

def load_data(path):
    data = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            data.append(json.loads(line))
    return data

def extract_states(data):
    result = []
    for i, item in enumerate(data):
        result.append({
            "id": f"sample_{i}",
            "proof_state": item.get("state", "")
        })
    return result

def split_state(state):
    parts = state.split("⊢")
    if len(parts) == 2:
        return parts[0].strip(), parts[1].strip()
    return state.strip(), ""