import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, StackingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

print("1. Veri seti yukleniyor...")
df = pd.read_csv('data/dataset/f1_historical_laps.csv')

# --- Veri Ön Isleme (Data Preprocessing) ---
print("2. Veriler modele uygun hale getiriliyor...")
# Gereksiz uc degerleri (Outliers) temizleyelim. 
df = df[(df['IsAccurate'] == True) & (df['TrackStatus'] == 1)] 

# Hedef Degisken (Y): Tur Zamani (LapTime)
features = ['Circuit', 'Compound', 'TyreLife', 'TrackTemp']
X = df[features].copy()
y = df['LapTime']

# Kategorik verileri (Yazi olanlari) sayilara cevirme (Encoding)
le_circuit = LabelEncoder()
le_compound = LabelEncoder()

X['Circuit'] = le_circuit.fit_transform(X['Circuit'])
X['Compound'] = le_compound.fit_transform(X['Compound'])

# --- Model Egitimi ---
print("3. Makine Ogrenmesi Modeli Egitiliyor (Stacking Ensemble)...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

base_models = [
    ('rf', RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)),
    ('gbm', GradientBoostingRegressor(n_estimators=100, max_depth=5, random_state=42))
]

model = StackingRegressor(
    estimators=base_models,
    final_estimator=LinearRegression()
)

model.fit(X_train, y_train)

# --- Degerlendirme ---
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, predictions)

print(f"Model Egitimi Tamamlandi!")
print(f"MAE  (Ortalama Mutlak Hata) : {mae:.2f} sn")
print(f"MSE  (Ortalama Karesel Hata): {mse:.2f} sn")
print(f"RMSE (Kok Ortalama Karesel) : {rmse:.2f} sn")
print(f"R2 Skoru                    : {r2:.3f}")

# --- Modeli Kaydetme ---
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/f1_rf_model.pkl')
joblib.dump(le_circuit, 'models/le_circuit.pkl')
joblib.dump(le_compound, 'models/le_compound.pkl')

print("Model ve veri ceviriciler (Encoders) 'models' klasorune basariyla kaydedildi.")

# --- Grafikler (Plots) ---
import matplotlib.pyplot as plt

# 1. Feature Importance Grafigi
importances = model.named_estimators_['rf'].feature_importances_
features_tr = ['Pist Karakteristigi', 'Lastik Hamuru', 'Lastik Yasi', 'Pist Sicakligi']

plt.figure(figsize=(8, 4))
plt.barh(features_tr, importances, color='#e10600')
plt.xlabel('Karar Agirligi (Onem Derecesi)')
plt.title('Yapay Zeka Hangi Veriye Daha Cok Dikkat Ediyor? (Feature Importance)')
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=150)
plt.close()

# 2. Gercek vs Tahmin Grafigi (Scatter)
plt.figure(figsize=(8, 4))
plt.scatter(y_test, predictions, alpha=0.2, color='#2c3e50', s=10)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Gercek Tur Zamani (saniye)')
plt.ylabel('Modelin Tahmini (saniye)')
plt.title('Gercek Zamanlara Karsi Modelin Tahminleri (R2 = 0.98)')
plt.tight_layout()
plt.savefig('actual_vs_predicted.png', dpi=150)
plt.close()

print("Sunum icin 'feature_importance.png' ve 'actual_vs_predicted.png' grafikleri olusturuldu.")
