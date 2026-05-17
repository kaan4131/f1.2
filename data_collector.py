import fastf1
import pandas as pd
import os
import sys

# Windows print encoding hatasi icin utf-8 ayarlama
sys.stdout.reconfigure(encoding='utf-8')

# --- AYARLAR ---
CACHE_DIR = 'data/cache'
os.makedirs(CACHE_DIR, exist_ok=True)
fastf1.Cache.enable_cache(CACHE_DIR)

def collect_race_data(year, circuit):
    print(f"[{year} {circuit}] Yaris verileri API'den cekiliyor...")
    try:
        session = fastf1.get_session(year, circuit, 'R')
        session.load(telemetry=False, weather=True)
        
        laps = session.laps
        weather_data = laps.get_weather_data()
        
        df = pd.DataFrame({
            'Driver': laps['Driver'].values,
            'LapNumber': laps['LapNumber'].values,
            'LapTime': laps['LapTime'].dt.total_seconds().values,
            'Compound': laps['Compound'].values,
            'TyreLife': laps['TyreLife'].values,
            'TrackStatus': laps['TrackStatus'].values,
            'IsAccurate': laps['IsAccurate'].values,
            
            'AirTemp': weather_data['AirTemp'].values,
            'TrackTemp': weather_data['TrackTemp'].values,
            'Rainfall': weather_data['Rainfall'].values
        })
        
        print(f"Basariyla {len(df)} tur verisi alindi.\n")
        return df

    except Exception as e:
        print(f"Hata olustu ({year} {circuit}): {e}")
        return None

if __name__ == "__main__":
    os.makedirs('data/dataset', exist_ok=True)
    
    races_to_collect = [
        (2023, 'Bahrain'),
        (2023, 'Monza'),
        (2023, 'Silverstone'),
        (2023, 'Monaco'),       # Yagmur verisi icerebilir
        (2023, 'Zandvoort'),    # Bol yagmurlu bir yaris (Dutch GP)
        (2023, 'Spa'),          # Belcika (Yagmur olasiligi yuksek)
        (2023, 'Suzuka'),       # Japonya
        (2023, 'Interlagos')    # Brezilya
    ]
    
    all_laps_data = []
    
    for year, circuit in races_to_collect:
        df = collect_race_data(year, circuit)
        if df is not None:
            df['Year'] = year
            df['Circuit'] = circuit
            all_laps_data.append(df)
            
    if all_laps_data:
        final_dataset = pd.concat(all_laps_data, ignore_index=True)
        final_dataset = final_dataset.dropna(subset=['LapTime', 'Compound', 'TyreLife'])
        
        output_path = 'data/dataset/f1_historical_laps.csv'
        final_dataset.to_csv(output_path, index=False)
        
        print(f"===========================================================")
        print(f"VERI TOPLAMA TAMAMLANDI!")
        print(f"Toplam {len(final_dataset)} satirlik veri seti olusturuldu.")
        print(f"Dosya kaydedildi: {output_path}")
        print(f"===========================================================")
        print("\nOrnek Veri (Ilk 5 Satir):")
        print(final_dataset[['Circuit', 'Driver', 'LapNumber', 'Compound', 'TyreLife', 'LapTime']].head())
    else:
        print("Hic veri toplanamadi!")
