Jest to prosty model regresji Random Forest. 
Używa danych ceny srebra w czasie od 2015-2026 roku 
Na podstawie zdefiniowanych cech: 
["Close", "High", "Low", "Open", "Volume"]
Dodatkowo tworzymy kolumne future_price która jest Ceną zamknięcia dnia poprzedniego -> nasza predykcja

future_price[i] = Close[i+1] 

X (cechy) = ["Close", "High", "Low", "Open", "Volume"]
Y (cel) = ["future_price"]

Random Forest to model zespołowy złożony z wielu drzew decyzyjnych:
- Każde drzewo uczy się na trochę innym podzbiorze danych i cech, dodatkowo shuffle = True
- Każde drzewo robi swoją prognozę.
- Wynik końcowy to średnia prognoz wszystkich drzew.
- Dobrze radzi sobie z nieliniowościami.

📘 Silver Price Predictor — README
📌 Opis projektu
Silver Price Predictor to prosta aplikacja Machine Learning udostępniona jako usługa webowa za pomocą FastAPI.
Model przewiduje cenę srebra następnego dnia na podstawie danych OHLCV:
- Open
- High
- Low
- Close
- Volume
Projekt składa się z dwóch głównych części:
- Trenowanie modelu ML (lokalnie, offline)
- Udostępnienie modelu jako API (FastAPI)
Model jest trenowany tylko raz, zapisywany do pliku model.pkl, a następnie ładowany przez aplikację FastAPI — zgodnie z wymaganiami zadania.

  
🤖 Trenowanie modelu
Model trenowany jest lokalnie za pomocą train_model.py.
Wykorzystane algorytmy i biblioteki:
- RandomForestRegressor (scikit-learn)
- Pandas
- Joblib
Po treningu model zapisuje się jako:
model/model.pkl


oraz generuje raport:
model_report.txt


🧩 Zarządzanie środowiskiem (uv)
Projekt wykorzystuje narzędzie uv do zarządzania środowiskiem i instalacją zależności.
🔹 Instalacja zależności
W katalogu głównym projektu:
uv sync


🌐 Uruchamianie API (FastAPI)
1. Aktywuj środowisko (np. Conda)
conda activate base


2. Przejdź do katalogu głównego projektu
cd Silver_Price_Predictor


3. Uruchom serwer FastAPI
python -m uvicorn app.main:app --reload


Serwer będzie dostępny pod:
- http://127.0.0.1:8000
- Dokumentacja interaktywna: http://127.0.0.1:8000/docs

📥 Endpointy API
🔹 GET /
Prosty endpoint testowy.
Przykład odpowiedzi:
{
  "message": "Silver Price Predictor API działa"
}


🔹 POST /predict
Przyjmuje dane wejściowe OHLCV i zwraca przewidywaną cenę srebra następnego dnia.
✔ Walidacja danych (Pydantic)
- wszystkie wartości muszą być nieujemne (ge=0)
- High ≥ Low
- High ≥ Close ≥ Low
- High ≥ Open ≥ Low
📤 Przykładowe pliki JSON wejściowy:

Przykład 1:
{
  "Close": 16.5,
  "High": 16.7,
  "Low": 16.3,
  "Open": 16.4,
  "Volume": 1200
}

Przykład z 10.02.2026: 
{
  "Close": 80.58,
  "High": 83.75,
  "Low": 79.61,
  "Open": 83.21,
  "Volume": 51870
}



📥 Przykładowa odpowiedź:
{
  "predicted_future_price": 16.92
}


🧪 Testowanie API
Najprościej użyć wbudowanej dokumentacji:
👉 http://127.0.0.1:8000/docs
Możesz tam:
- zobaczyć strukturę danych,
- wysłać przykładowe zapytania,
- przetestować walidację,
- obejrzeć odpowiedzi modelu.

🛠 Technologie
- Python 3.10+
- FastAPI
- Uvicorn
- scikit-learn
- Pandas
- Joblib
- Pydantic







