# src/pipeline.py
from src.load import load_data, extract_states, split_state
from src.tokenizer import tokenize
from src.classify import classify
from src.normalize import normalize
import json
import os
import re

def replace_variables(text):
    """
    Replace variables (like A, B, x, M) with single identifiers v0, v1, ...
    """
    # Find all variable-like tokens: starts with uppercase or lowercase letters
    variables = re.findall(r'\b[A-Za-z][0-9]*\b', text)
    mapping = {var: f"v{i}" for i, var in enumerate(sorted(set(variables)))}
    for var, v_id in mapping.items():
        text = re.sub(rf'\b{var}\b', v_id, text)
    return text

def run_pipeline(input_path, output_path):
    # Load raw data
    data = load_data(input_path)
    # Extract proof states
    states = extract_states(data)

    results = []

    for i, item in enumerate(states):
        context, goal = split_state(item["proof_state"])

        # Tokenize, classify types, normalize
        tokens = tokenize(item["proof_state"])
        typed = classify(tokens)
        normalized = normalize(typed)

        # Replace variables with single identifiers
        context_norm = replace_variables(context)
        goal_norm = replace_variables(goal)

        results.append({
            "id": item["id"],
            "context": context_norm,
            "goal": goal_norm,
            "tokens": tokens,
            "typed_tokens": typed,
            "normalized_tokens": normalized
        })

        # Print progress every 10 items
        if i % 10 == 0:
            print(f"Processed {i} proof states...", flush=True)

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Save processed data to JSON
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"Pipeline finished! {len(results)} proof states processed.")