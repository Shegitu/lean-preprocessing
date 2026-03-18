from datasets import load_dataset
import json
import os

os.makedirs("..data/raw", exist_ok=True)

dataset = load_dataset("cat-searcher/leandojo-benchmark-4-random")

train_data = dataset["train"]

with open("..data/raw/train.json", "w", encoding="utf-8") as f:
    for item in train_data:
        f.write(json.dumps(item) + "\n")