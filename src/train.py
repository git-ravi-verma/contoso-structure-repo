"""Synthetic example: no clinical data and no model training run."""
from pathlib import Path

def describe_inputs():
    print("Example environment path:", Path("src/training-env.yml"))
    print("Example model metadata path:", Path("model-card-root.md"))

if __name__ == "__main__":
    describe_inputs()
