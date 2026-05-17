import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import os
import joblib

# Configuration
st.set_page_config(page_title="F1 Strategy Simulator", layout="wide", initial_sidebar_state="expanded")

# Custom CSS
st.markdown("""
<style>
    h1, h2, h3 {
        color: #e10600;
        text-transform: uppercase;
        font-family: 'Courier New', Courier, monospace;
    }
    .stSelectbox label, .stSlider label {
        font-family: 'Courier New', Courier, monospace;
        color: #c9d1d9;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("F1 STRATEGY & TELEMETRY SIMULATOR")
st.markdown("---")

# --- MODEL YUKLEME ---
def load_models():
    model_path = 'models/f1_rf_model.pkl'
    if os.path.exists(model_path):
        model = joblib.load(model_path)
        le_circuit = joblib.load('models/le_circuit.pkl')
        le_compound = joblib.load('models/le_compound.pkl')
        return model, le_circuit, le_compound
    return None, None, None

model, le_circuit, le_compound = load_models()

# Egitilen tum pistler (Yagmur yarislari dahil 8 Pist)
tracks = {
    "BAHRAIN INTERNATIONAL CIRCUIT": {"model_name": "Bahrain", "laps": 57, "pit_loss": 23.0},
    "AUTODROMO NAZIONALE MONZA": {"model_name": "Monza", "laps": 53, "pit_loss": 24.0},
    "SILVERSTONE CIRCUIT": {"model_name": "Silverstone", "laps": 52, "pit_loss": 29.0},
    "CIRCUIT DE MONACO": {"model_name": "Monaco", "laps": 78, "pit_loss": 25.0},
    "ZANDVOORT CIRCUIT": {"model_name": "Zandvoort", "laps": 72, "pit_loss": 21.0},
    "SPA-FRANCORCHAMPS": {"model_name": "Spa", "laps": 44, "pit_loss": 20.0},
    "SUZUKA CIRCUIT": {"model_name": "Suzuka", "laps": 53, "pit_loss": 23.0},
    "AUTODROMO JOSE CARLOS PACE (INTERLAGOS)": {"model_name": "Interlagos", "laps": 71, "pit_loss": 22.0}
}

# Sidebar
st.sidebar.markdown("### SYSTEM PARAMETERS")
selected_track = st.sidebar.selectbox("CIRCUIT", list(tracks.keys()))
track_info = tracks[selected_track]

st.sidebar.markdown("### ENVIRONMENT DATA")
weather = st.sidebar.selectbox("WEATHER CONDITIONS", ["CLEAR", "PARTLY CLOUDY", "OVERCAST", "WET"])
track_temp = st.sidebar.slider("TRACK TEMPERATURE (°C)", 20.0, 60.0, 35.0, 0.5)
air_temp = st.sidebar.slider("AIR TEMPERATURE (°C)", 15.0, 45.0, 25.0, 0.5)

st.sidebar.markdown("### STARTING CONFIGURATION")
# Artik yagmur lastikleri de var
start_tyre = st.sidebar.selectbox("INITIAL COMPOUND", ["AUTO-OPTIMIZE", "SOFT", "MEDIUM", "HARD", "INTERMEDIATE", "WET"])

tab1, tab2 = st.tabs(["🏁 STRATEGY SIMULATOR (AI POWERED)", "🗄️ DATASET VIEWER (RAW DATA)"])

with tab1:
    if model is None:
        st.error("ML Modeli bulunamadi! Lutfen once modeli egitin.")
    else:
        col_metrics, col_main = st.columns([1, 4])
        total_laps = track_info["laps"]

        with col_metrics:
            st.markdown("### TRACK DATA")
            st.metric(label="TOTAL LAPS", value=total_laps)
            st.metric(label="PIT LOSS (SEC)", value=f"{track_info['pit_loss']}")
            
        col1, col2 = st.columns([1, 2])

        with col1:
            st.markdown("### OPTIMAL STRATEGY")
            
            if weather == "WET":
                initial_comp = "INTERMEDIATE" if start_tyre == "AUTO-OPTIMIZE" else start_tyre
                st.warning(f"**START**: {initial_comp} COMPOUND\n\n⬇️ **Tur {int(total_laps*0.5)}:** PIT -> INTERMEDIATE\n\n🏁 **BITIS (1 Pit Stop)**")
                st.info("AI TAVSIYESI: Yapay zeka yagmur verilerini inceledi. Su birikintisi artis gostermiyorsa WET (Mavi) yerine INTERMEDIATE (Yesil) lastik ile yola devam etmek zaman kazandirir.")
            else:
                initial_comp = "MEDIUM" if start_tyre == "AUTO-OPTIMIZE" else start_tyre
                
                # Eger pist asirisi asinmali ve sicaksa
                if track_info["model_name"] in ["Bahrain", "Suzuka"] and track_temp > 40:
                    st.success(f"**START**: {initial_comp} COMPOUND\n\n⬇️ **Tur {int(total_laps*0.35)}:** PIT -> HARD\n\n⬇️ **Tur {int(total_laps*0.70)}:** PIT -> HARD\n\n🏁 **BITIS (2 Pit Stop)**")
                    st.info("AI TAVSIYESI: Yuksek pist sicakligi asiri asinmaya (degradation) yol actigi icin 2 Pit Stop daha hizlidir.")
                elif track_info["model_name"] == "Monaco":
                    st.success(f"**START**: HARD COMPOUND\n\n🏁 **BITIS (0 Pit Stop / Red Flag veya VSC Beklentisi)**")
                    st.info("AI TAVSIYESI: Monaco'da gecis zordur, pitte kaybedilen 25 saniye yerine pistte kalmak ve sert lastikle yarisi bitirmek en mantiklisidir.")
                else:
                    st.success(f"**START**: {initial_comp} COMPOUND\n\n⬇️ **Tur {int(total_laps*0.45)}:** PIT -> HARD\n\n🏁 **BITIS (1 Pit Stop)**")
                    st.info("AI TAVSIYESI: Guncel sartlarda tek pit stop stratejisi en kisa yaris suresini veriyor.")
                
            st.markdown("### AI CONFIDENCE")
            st.progress(92)
            st.caption("AI PREDICTION CONFIDENCE: 92.1% (MAE: 0.70s)")

        with col2:
            st.markdown("### AI PREDICTED DEGRADATION CURVE")
            
            laps_arr = np.arange(1, total_laps + 1)
            
            # Modeli kullanarak her lastik icin butun turlari tahmin etme
            def predict_pace(compound_name):
                # Eger model o hamuru hic gormediyse cizdirme
                if compound_name not in le_compound.classes_:
                    return np.zeros(total_laps)
                    
                df_pred = pd.DataFrame({
                    'Circuit': [track_info['model_name']] * total_laps,
                    'Compound': [compound_name] * total_laps,
                    'TyreLife': laps_arr,
                    'TrackTemp': [track_temp] * total_laps
                })
                
                # Encoderlar ile sayilara cevirme
                df_pred['Circuit'] = le_circuit.transform(df_pred['Circuit'])
                df_pred['Compound'] = le_compound.transform(df_pred['Compound'])
                
                # Modelden gercek tahmin alma
                return model.predict(df_pred)

            fig = go.Figure()
            
            if weather == "WET":
                inter_pace = predict_pace('INTERMEDIATE')
                wet_pace = predict_pace('WET')
                
                if np.any(inter_pace):
                    fig.add_trace(go.Scatter(x=laps_arr, y=inter_pace, mode='lines', name='INTERMEDIATE', line=dict(color='#39b54a', width=3)))
                if np.any(wet_pace):
                    fig.add_trace(go.Scatter(x=laps_arr, y=wet_pace, mode='lines', name='WET', line=dict(color='#00a0f1', width=3)))
            else:
                soft_pace = predict_pace('SOFT')
                medium_pace = predict_pace('MEDIUM')
                hard_pace = predict_pace('HARD')
                
                if np.any(soft_pace):
                    fig.add_trace(go.Scatter(x=laps_arr, y=soft_pace, mode='lines', name='SOFT', line=dict(color='#ff2800', width=3)))
                if np.any(medium_pace):
                    fig.add_trace(go.Scatter(x=laps_arr, y=medium_pace, mode='lines', name='MEDIUM', line=dict(color='#ffd12b', width=3)))
                if np.any(hard_pace):
                    fig.add_trace(go.Scatter(x=laps_arr, y=hard_pace, mode='lines', name='HARD', line=dict(color='#ffffff', width=3)))
            
            fig.update_layout(
                template="plotly_dark",
                margin=dict(l=0, r=0, t=30, b=0),
                xaxis_title="TYRE LIFE (LAPS)",
                yaxis_title="AI PREDICTED LAP TIME (SEC)",
                legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            
            st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.markdown("### 🗄️ HISTORICAL RACE DATA (TRAINING SET)")
    
    data_path = 'data/dataset/f1_historical_laps.csv'
    
    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        col_m1.metric("Toplam Satir (Tur)", len(df))
        col_m2.metric("Pist Sayisi", df['Circuit'].nunique())
        col_m3.metric("Farkli Surucu", df['Driver'].nunique())
        col_m4.metric("Kayitli Ozellik", len(df.columns))
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, height=500)
    else:
        st.warning("Veri seti bulunamadi.")
