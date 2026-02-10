import joblib
from pathlib import Path

# Dzięki Path ścieżka działa niezależnie od miejsca uruchomienia.
MODEL_PATH = Path(__file__).resolve().parent.parent / "model" / "model.pkl"

model = joblib.load(MODEL_PATH)

