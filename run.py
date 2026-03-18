# run.py
from src.pipeline import run_pipeline

input_path = "data/raw/train.json"        # Raw Lean dataset
output_path = "data/processed/train_processed.json"  # Processed output

print("Starting pipeline...")
run_pipeline(input_path, output_path)