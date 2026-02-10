import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

# 1. Wczytanie danych
df = pd.read_csv("../data/silver_prices_ready.csv")

# 2. Walidacja i przygotowanie danych
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date").reset_index(drop=True)

# Tworzymy future_price = Close z następnego dnia
df["future_price"] = df["Close"].shift(-1)

# Usuwamy ostatni wiersz, brak close z jutra
df = df.dropna(subset=["future_price"])

# Sprawdzamy braki
print("Missing values:\n", df.isna().sum())

# 3. Wybór cech
features = ["Close", "High", "Low", "Open", "Volume"]
target = "future_price"

X = df[features]
y = df[target]

# 4. Podział na train/test ->  sprawdzić, czy model generalizuje, więc dzielimy dane na:
# - zbiór treningowy – model się uczy,
# - zbiór testowy – model jest oceniany na danych, których „nie widział”.
# shuffle = True, miesza kolejność nauki -> dało lepsze dopasowanie modelu, ponieważ są duze wahania ceny na przestrzeni ostatnich lat
# test_size=0.2 – 20% ostatnich obserwacji idzie na test.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=True
)

# 5. Model: Random Forest
#- n_estimators – im więcej drzew, tym zwykle lepiej, ale wolniej.
# - max_depth – ogranicza złożoność drzew (mniejsze przeuczenie).
# - random_state – żeby wyniki były powtarzalne.
# - n_jobs=-1 – przyspiesza obliczenia (równoległe liczenie).

rf = RandomForestRegressor(
    n_estimators=300,
    max_depth=50,
    random_state=42,
    n_jobs=-1
)

rf.fit(X_train, y_train)
y_pred = rf.predict(X_test)

# 6. Ocena jakości
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\n=== Random Forest Results ===")
print("MAE:", mae)
print("R2:", r2)

# 7. Zapis modelu
joblib.dump(rf, "model.pkl")
print("\nModel zapisany jako model.pkl")

# --- Zapis raportu do pliku TXT ---
with open("model_report.txt", "w") as f:
    f.write("=== Random Forest Model Report ===\n")
    f.write(f"n_estimators: 300\n")
    f.write(f"max_depth: 50\n")
    f.write(f"MAE: {mae}\n")
    f.write(f"R2: {r2}\n")
    f.write("\nModel saved as model.pkl\n")
