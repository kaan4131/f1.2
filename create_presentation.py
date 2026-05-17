from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

# --- RENK PALETI ---
BLACK     = RGBColor(10,  10,  15)
DARK_GREY = RGBColor(22,  25,  35)
MID_GREY  = RGBColor(45,  50,  65)
LIGHT_TXT = RGBColor(220, 220, 230)
WHITE     = RGBColor(255, 255, 255)
F1_RED    = RGBColor(225,   6,   0)
ACCENT    = RGBColor(255, 180,   0)  # Altin vurgu

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)

# -------------------------------------------------------
# YARDIMCI FONKSIYONLAR
# -------------------------------------------------------
def bg(slide, color=DARK_GREY):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def rect(slide, l, t, w, h, color, alpha=None):
    s = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = color
    s.line.fill.background()
    return s

def txtbox(slide, text, l, t, w, h, size=18, bold=False, color=LIGHT_TXT, align=PP_ALIGN.LEFT):
    txb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf  = txb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name  = "Calibri"
    run.font.size  = Pt(size)
    run.font.bold  = bold
    run.font.color.rgb = color
    return txb

def slide_header(slide, title, subtitle=""):
    """Standart üst bar: kırmızı sol sütun + büyük başlık"""
    bg(slide)
    # Üst kırmızı çizgi
    rect(slide, 0, 0, 13.333, 0.08, F1_RED)
    # Sol kırmızı çizgi aksan
    rect(slide, 0.45, 1.0, 0.06, 5.5, F1_RED)
    # Başlık
    txtbox(slide, title,    0.65, 0.95, 11.0, 0.9, size=28, bold=True, color=WHITE)
    if subtitle:
        txtbox(slide, subtitle, 0.65, 1.75, 11.0, 0.4, size=14, color=ACCENT)
    # Alt şerit
    rect(slide, 0, 7.25, 13.333, 0.25, MID_GREY)
    txtbox(slide, "F1 Strateji Simülasyonu  •  Makine Öğrenmesi Projesi  •  2025",
           0, 7.25, 13.333, 0.25, size=10, color=RGBColor(130,130,150), align=PP_ALIGN.CENTER)

# -------------------------------------------------------
# SLAYT 1 — KAPAK
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
bg(sl, BLACK)
rect(sl, 0, 0,      13.333, 0.10, F1_RED)
rect(sl, 0, 7.40,   13.333, 0.10, F1_RED)
# Dikey kırmızı aksanlar
rect(sl, 0.30, 1.5, 0.08, 4.5, F1_RED)
rect(sl, 0.50, 1.5, 0.02, 4.5, RGBColor(120,0,0))
# Ana başlık
txb = sl.shapes.add_textbox(Inches(0.9), Inches(1.8), Inches(11.0), Inches(1.5))
tf  = txb.text_frame
p   = tf.paragraphs[0]
run = p.add_run(); run.text = "MAKİNE ÖĞRENMESİ İLE"
run.font.name = "Calibri"; run.font.size = Pt(38); run.font.bold = True; run.font.color.rgb = WHITE
txb2 = sl.shapes.add_textbox(Inches(0.9), Inches(3.1), Inches(11.0), Inches(1.2))
tf2  = txb2.text_frame
p2   = tf2.paragraphs[0]
run2 = p2.add_run(); run2.text = "F1 STRATEJI SİMÜLASYONU"
run2.font.name = "Calibri"; run2.font.size = Pt(48); run2.font.bold = True; run2.font.color.rgb = F1_RED
# Alt bilgi
txtbox(sl, "Karar Destek Sistemi & Telemetri Analizi",  0.9, 4.5, 10, 0.5, size=20, color=ACCENT)
txtbox(sl, "Makine Öğrenmesi Dönem Projesi  •  2025",   0.9, 5.1, 10, 0.4, size=14, color=RGBColor(140,140,160))
rect(sl, 0.9, 5.7, 4.0, 0.06, ACCENT)

# -------------------------------------------------------
# SLAYT 2 — PROJE AMACI
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "PROJE AMACI VE KAPSAMI", "Genel Bakış")
bullets = [
    "🏎  Gerçek F1 yarış telemetri verileri üzerinde Makine Öğrenmesi uygulaması geliştirme",
    "🔮  Lastik aşınma (degradation) süreçlerini anlık çevre koşullarına göre simüle etme",
    "🏁  Optimal pit stop stratejisi belirleyen veri tabanlı Karar Destek Sistemi (DSS) oluşturma",
    "📊  Gelişmiş Stacking Ensemble yöntemi ile tahmin doğruluğunu maksimize etme",
]
for i, b in enumerate(bullets):
    rect(sl, 0.65, 2.25+i*1.1, 11.7, 0.85, MID_GREY)
    txtbox(sl, b, 0.9, 2.32+i*1.1, 11.3, 0.7, size=17, color=LIGHT_TXT)

# -------------------------------------------------------
# SLAYT 3 — VERİ TOPLAMA
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "VERİ TOPLAMA — DATA COLLECTION", "FastF1 API • 2023 Sezonu")
# Sol panel
rect(sl, 0.65, 2.1, 5.9, 4.8, MID_GREY)
txtbox(sl, "VERİ KAYNAĞI", 0.9, 2.2, 5.4, 0.4, size=11, bold=True, color=ACCENT)
rows = [("API", "FastF1 (Resmi F1 Telemetri)"), ("Sezon", "2023"), ("Pist Sayısı", "8 Farklı Devre"),
        ("Toplam Satır", "9.232 Kayıt"), ("Hava Tipi", "Kuru + Yağmurlu"), ("Format", "CSV (Yapılandırılmış Veri)")]
for i, (k,v) in enumerate(rows):
    y = 2.75 + i*0.63
    txtbox(sl, k+":", 0.9, y, 2.0, 0.5, size=13, bold=True, color=ACCENT)
    txtbox(sl, v,     2.9, y, 3.4, 0.5, size=13, color=LIGHT_TXT)
# Sağ panel - pistler
rect(sl, 6.9, 2.1, 5.9, 4.8, MID_GREY)
txtbox(sl, "DEVRELER", 7.15, 2.2, 5.4, 0.4, size=11, bold=True, color=ACCENT)
circuits = ["🇧🇭  Bahrain Int. Circuit",  "🇮🇹  Autodromo di Monza",
            "🇬🇧  Silverstone Circuit",   "🇲🇨  Circuit de Monaco",
            "🇳🇱  Zandvoort Circuit",     "🇧🇪  Spa-Francorchamps",
            "🇯🇵  Suzuka Circuit",        "🇧🇷  Interlagos Circuit"]
for i, c in enumerate(circuits):
    txtbox(sl, c, 7.15, 2.75+i*0.53, 5.4, 0.45, size=13, color=LIGHT_TXT)

# -------------------------------------------------------
# SLAYT 4 — FEATURES
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "GİRDİ ÖZELLİKLERİ — FEATURES", "Model Karar Değişkenleri")
feat = [("Circuit","Pist karakteri & aşınma seviyesi (Kategorik)", "🏟"),
        ("Compound","Lastik hamuru: Soft / Medium / Hard / Inter / Wet (Kategorik)", "🟡"),
        ("TyreLife","Lastiğin kullanıldığı tur sayısı (Sayısal)", "🔢"),
        ("TrackTemp","Anlık asfalt sıcaklığı °C (Sayısal — Slider)", "🌡")]
for i, (name, desc, icon) in enumerate(feat):
    x_base = 0.65 + i * 3.15
    rect(sl, x_base, 2.1, 3.0, 3.5, MID_GREY)
    txtbox(sl, icon,  x_base+0.2, 2.2,  2.6, 0.6, size=30, color=WHITE)
    txtbox(sl, name,  x_base+0.2, 2.85, 2.6, 0.5, size=16, bold=True, color=F1_RED)
    txtbox(sl, desc,  x_base+0.2, 3.4,  2.6, 1.5, size=12, color=LIGHT_TXT)
# Hedef değişken
rect(sl, 0.65, 5.75, 12.0, 0.9, F1_RED)
txtbox(sl, "🎯  HEDEF DEĞİŞKEN (Y):   LapTime  —  Saniye cinsinden tur süresi (Sürekli / Regression)",
       0.9, 5.9, 11.7, 0.6, size=16, bold=True, color=WHITE)

# -------------------------------------------------------
# SLAYT 5 — PREPROCESSİNG
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "VERİ ÖN İŞLEME — PREPROCESSING", "Temiz Veri → Güvenilir Model")
steps = [
    ("1", "OUTLIER TEMİZLİĞİ",    "IsAccurate == True filtresi uygulandı.\nKaza turları, pit-stop turları ve düzensiz turlar veri setinden çıkarıldı."),
    ("2", "SAFETY CAR FİLTRESİ",  "TrackStatus == 1 koşulu ile yalnızca yeşil bayrak altındaki temiz yarış turları seçildi."),
    ("3", "KATEGORİK DÖNÜŞÜM",    "LabelEncoder kullanılarak Circuit (pist) ve Compound (lastik) sütunları sayısal forma çevrildi."),
    ("4", "TRAIN / TEST AYRIMI",   "Veri %80 eğitim — %20 test olarak stratified biçimde ayrıldı. (random_state=42)"),
]
for i, (num, title, desc) in enumerate(steps):
    y = 2.05 + i*1.3
    rect(sl, 0.65, y, 0.55, 1.05, F1_RED)
    txtbox(sl, num, 0.65, y+0.15, 0.55, 0.7, size=24, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    rect(sl, 1.25, y, 11.1, 1.05, MID_GREY)
    txtbox(sl, title, 1.45, y+0.05, 10.7, 0.38, size=14, bold=True, color=ACCENT)
    txtbox(sl, desc,  1.45, y+0.42, 10.7, 0.58, size=12, color=LIGHT_TXT)

# -------------------------------------------------------
# SLAYT 6 — STACKING MİMARİSİ
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "MODEL MİMARİSİ — STACKING ENSEMBLE", "Ensemble Learning • İki Katman")
# Katman 1 başlık
rect(sl, 0.65, 2.05, 12.0, 0.4, MID_GREY)
txtbox(sl, "KATMAN 1  —  BASE MODELS (Temel Modeller)", 0.9, 2.1, 11.5, 0.35, size=13, bold=True, color=ACCENT)
# RF kutusu
rect(sl, 0.65, 2.55, 5.8, 2.0, RGBColor(35,40,55))
txtbox(sl, "🌲  Random Forest Regressor", 0.85, 2.6,  5.4, 0.45, size=15, bold=True, color=WHITE)
txtbox(sl, "n_estimators: 100\nmax_depth: 10\nrandom_state: 42", 0.85, 3.1, 5.4, 1.2, size=13, color=LIGHT_TXT)
# GBM kutusu
rect(sl, 6.85, 2.55, 5.8, 2.0, RGBColor(35,40,55))
txtbox(sl, "⚡  Gradient Boosting Regressor", 7.05, 2.6, 5.4, 0.45, size=15, bold=True, color=WHITE)
txtbox(sl, "n_estimators: 100\nmax_depth: 5\nrandom_state: 42", 7.05, 3.1, 5.4, 1.2, size=13, color=LIGHT_TXT)
# Ok simgesi
txtbox(sl, "↓", 6.2, 4.55, 1.0, 0.5, size=22, bold=True, color=F1_RED, align=PP_ALIGN.CENTER)
# Katman 2
rect(sl, 0.65, 5.1, 12.0, 0.4, MID_GREY)
txtbox(sl, "KATMAN 2  —  META MODEL (Üst Model)", 0.9, 5.15, 11.5, 0.35, size=13, bold=True, color=ACCENT)
rect(sl, 0.65, 5.55, 12.0, 1.0, F1_RED)
txtbox(sl, "📐  Linear Regression  —  İki temel modelin tahminlerini birleştirerek nihai kararı üretir.",
       0.9, 5.7, 11.7, 0.75, size=16, bold=True, color=WHITE)

# -------------------------------------------------------
# SLAYT 7 — METRİK TABLOSU
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "MODEL BAŞARI METRİKLERİ", "Stacking Ensemble — Test Seti Sonuçları")
# Tablo verisi
rows_data = [
    ("Ortalama Mutlak Hata",     "MAE",  "0.75 sn",  "Tahminlerin gerçekten ortalama sapması"),
    ("Hata Kareler Ortalaması",  "MSE",  "1.61",     "Büyük hataları daha ağırlıklı ölçer"),
    ("Kök Ort. Karesel Hata",    "RMSE", "1.27 sn",  "MAE ile tutarlı, birim cinsinden hata"),
    ("Açıklanabilirlik Skoru",   "R²",   "0.979",    "Modelin veriyi %97.9 oranında açıkladığını gösterir"),
]
col_w = [3.4, 1.2, 1.7, 5.3]
col_x = [0.65, 4.1, 5.35, 7.1]
hdrs  = ["Metrik Adı", "Kısaltma", "Değer", "Açıklama"]
for ci, (hdr, x, w) in enumerate(zip(hdrs, col_x, col_w)):
    rect(sl, x, 2.1, w-0.05, 0.55, F1_RED)
    txtbox(sl, hdr, x+0.1, 2.18, w-0.15, 0.4, size=13, bold=True, color=WHITE)
for ri, row in enumerate(rows_data):
    for ci, (cell, x, w) in enumerate(zip(row, col_x, col_w)):
        c = MID_GREY if ri % 2 == 0 else RGBColor(35,40,55)
        rect(sl, x, 2.7+ri*0.88, w-0.05, 0.83, c)
        col_c = ACCENT if ci == 2 else LIGHT_TXT
        txtbox(sl, cell, x+0.1, 2.78+ri*0.88, w-0.15, 0.65, size=13, bold=(ci==2), color=col_c)
# Not
rect(sl, 0.65, 6.35, 12.0, 0.7, RGBColor(35,40,55))
txtbox(sl, "ℹ️  Tur zamanı tahmin edildiğinden bu bir Regresyon problemidir. Sınıflandırma problemlerine özgü Confusion Matrix kullanılmamıştır.",
       0.9, 6.45, 11.7, 0.5, size=12, color=RGBColor(160,160,180))

# -------------------------------------------------------
# SLAYT 8 — FEATURE IMPORTANCE GRAFİĞİ
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "MODEL KARAR AGIRLIKLARI", "Feature Importance — Random Forest Base Model")
if os.path.exists('feature_importance.png'):
    sl.shapes.add_picture('feature_importance.png', Inches(1.5), Inches(1.9), height=Inches(4.8))
else:
    txtbox(sl, "feature_importance.png bulunamadı. Önce train_model.py çalıştırın.", 1.5, 3.0, 10.0, 1.0, size=14, color=F1_RED)

# -------------------------------------------------------
# SLAYT 9 — SCATTER PLOT
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "GERÇEK vs TAHMİN", "Actual vs Predicted Lap Time — Scatter Plot")
if os.path.exists('actual_vs_predicted.png'):
    sl.shapes.add_picture('actual_vs_predicted.png', Inches(2.0), Inches(1.9), height=Inches(4.8))
else:
    txtbox(sl, "actual_vs_predicted.png bulunamadı. Önce train_model.py çalıştırın.", 1.5, 3.0, 10.0, 1.0, size=14, color=F1_RED)

# -------------------------------------------------------
# SLAYT 10 — UYGULAMA (UI)
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
slide_header(sl, "KARAR DESTEK SİSTEMİ", "Streamlit Web Uygulaması — Canlı Demo")
cards = [
    ("🖥  Arayüz",          "Streamlit ile geliştirilen etkileşimli profesyonel web paneli"),
    ("📈  Görselleştirme",  "Plotly kullanılarak lastik aşınma eğrileri anlık dinamik grafik"),
    ("⚙️  Simülasyon",      "Kullanıcı sıcaklık/pist seçimini değiştirince AI anında yeniden tahmin yapar"),
    ("🏁  Strateji",        "Model tarafından optimize edilen pit stop turu ve lastik seçimi önerisi"),
    ("📦  Deployment",      "Eğitilen Stacking modeli .pkl dosyasına kaydedilerek production ortamına alındı"),
    ("🌧  Yağmur Desteği",  "INTERMEDIATE ve WET lastik tahminleri yağmurlu senaryolarda otomatik aktif"),
]
for i, (title, desc) in enumerate(cards):
    row = i // 2
    col = i %  2
    x = 0.65 + col * 6.35
    y = 2.05 + row * 1.65
    rect(sl, x, y, 6.2, 1.5, MID_GREY)
    txtbox(sl, title, x+0.2, y+0.1, 5.8, 0.45, size=14, bold=True, color=ACCENT)
    txtbox(sl, desc,  x+0.2, y+0.55, 5.8, 0.8,  size=12, color=LIGHT_TXT)

# -------------------------------------------------------
# SLAYT 11 — KAPANIŞ
# -------------------------------------------------------
sl = prs.slides.add_slide(prs.slide_layouts[6])
bg(sl, BLACK)
rect(sl, 0, 0,    13.333, 0.10, F1_RED)
rect(sl, 0, 7.40, 13.333, 0.10, F1_RED)
rect(sl, 0.30, 2.0, 0.08, 3.5, F1_RED)
txtbox(sl, "TEŞEKKÜRLER", 0.65, 2.5, 11.5, 1.2, size=52, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txtbox(sl, "Sorularınız için hazırız.", 0.65, 3.9, 11.5, 0.6, size=22, color=ACCENT, align=PP_ALIGN.CENTER)
rect(sl, 4.5, 4.75, 4.333, 0.06, F1_RED)
txtbox(sl, "F1 Strateji Simülasyonu  •  Makine Öğrenmesi Projesi  •  2025",
       0.65, 5.1, 11.5, 0.4, size=13, color=RGBColor(130,130,150), align=PP_ALIGN.CENTER)

# --- KAYDET ---
prs.save('F1_Strateji_Sunumu_Final.pptx')
print("Final sunum basariyla olusturuldu: F1_Strateji_Sunumu_Final.pptx")
