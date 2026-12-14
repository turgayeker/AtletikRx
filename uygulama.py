import streamlit as st
import plotly.graph_objects as go
import math
from datetime import datetime
from fpdf import FPDF

st.set_page_config(page_title="AtletikRx Pro v3.2 | Dijital Performans Laboratuvarı", page_icon="⚡", layout="wide")

st.markdown("""
    <style>
    .main {background-color: #0e1117;}
    div[data-testid="stMetricValue"] {font-size: 23px; font-weight: 700;}
    .stTabs [data-baseweb="tab-list"] {gap: 8px;}
    .stTabs [data-baseweb="tab"] {background-color: #161b22; border-radius: 8px; padding: 8px 16px;}
    </style>
""", unsafe_allow_html=True)

def tr_temizle(metin):
    degisim = {
        "ş": "s", "Ş": "S", "ğ": "g", "Ğ": "G",
        "ü": "u", "Ü": "U", "ö": "o", "Ö": "O",
        "ç": "c", "Ç": "C", "ı": "i", "İ": "I",
        "—": "-", "–": "-", "→": "->"
    }
    for k, v in degisim.items():
        metin = metin.replace(k, v)
    return metin.encode("latin-1", "ignore").decode("latin-1")

def pdf_olustur(veri):
    pdf = FPDF()
    pdf.set_margins(10, 10, 10)
    pdf.set_auto_page_break(auto=True, margin=12)
    pdf.add_page()
    
    # Üst Kurumsal Başlık
    pdf.set_fill_color(15, 23, 42)
    pdf.rect(0, 0, 210, 32, 'F')
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_xy(10, 7)
    pdf.cell(190, 10, "ATLETIKRX PRO - DIJITAL PERFORMANS & KINEZYOLOJI KARNESI", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_x(10)
    pdf.cell(190, 6, f"Rapor Tarihi: {datetime.now().strftime('%d.%m.%Y %H:%M')} | Bilimsel Karar Destek Sistemi", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(10)

    # 1. Sporcu Künyesi
    pdf.set_text_color(15, 23, 42)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_x(10)
    pdf.cell(190, 8, tr_temizle(f"1. SPORCU PROFILI & ANTROPOMETRI: {veri['ad']}"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_x(10)
    pdf.cell(190, 6, tr_temizle(f"Yas: {veri['yas']} ({veri['cinsiyet']}) | Spor Yasi: {veri['spor_yasi']} yil | Boy: {veri['boy']} cm | Kilo: {veri['kilo']} kg | VKI: {veri['vki']:.1f}"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(10)
    pdf.cell(190, 6, tr_temizle(f"Apeks Indeksi: {veri['apeks']:+.1f} cm | Biyolojik Olgunluk (PHV): {veri['phv']:+.2f} yil | Yag Orani: %{veri['yag']:.1f} | Somatotip: {veri['somatotip']}"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    # 2. Biyomekanik & Fizyolojik Çıktılar
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_x(10)
    pdf.cell(190, 8, "2. BIYOMEKANIK & FIZYOLOJIK PERFORMANS ANALIZI", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    metrik_satirlari = [
        f"- Sayers Pik Guc: {veri['pik_guc']:.0f} W ({veri['rel_guc']:.2f} W/kg) | Tahmini 1RM Squat: {veri['1rm']:.0f} kg",
        f"- Eksantrik Kullanim Orani (EUR): {veri['eur']:.2f} | Reaktif Kuvvet Indeksi (RSI): {veri['rsi']:.2f}",
        f"- 10m Sprint: {veri['s10']} sn | COD Deficit: {veri['cod']:.2f} sn | Reaksiyon Zamani: {veri['reak']} ms",
        f"- Tahmini VO2max: {veri['vo2']:.1f} ml/kg/dk | Vift: {veri['vift']} km/sa | RAST Yorgunluk: %{veri['fi']:.1f}",
        f"- Bacak Simetrisi (LSI): %{veri['lsi']:.1f} | Y-Denge Bilesik Skor: %{veri['ybt']:.1f}"
    ]
    for s in metrik_satirlari:
        pdf.set_x(10)
        pdf.cell(190, 6, tr_temizle(s), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    # 3. Branş Eşleşmeleri
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_x(10)
    pdf.cell(190, 8, "3. EN UYGUN BRANS & MEVKI ESLESMELERI", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    for i, (b_ad, b_puan, b_mevki) in enumerate(veri['branslar'][:3], 1):
        temiz_brans = b_ad.split(" ", 1)[1] if " " in b_ad else b_ad
        pdf.set_x(10)
        pdf.cell(190, 6, tr_temizle(f"{i}. {temiz_brans} (%{min(98, b_puan)} Uyum) -> {b_mevki}"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    # 4. Kırmızı Bayraklar
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(185, 28, 28)
    pdf.set_x(10)
    pdf.cell(190, 8, "4. KIRMIZI BAYRAK & SAKATLIK RISK KALKANI", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9.5)
    if veri['uyarilar']:
        for u in veri['uyarilar']:
            temiz_u = tr_temizle(u.replace("**", "").replace("`", ""))
            pdf.set_x(10)
            pdf.multi_cell(190, 5, f"! {temiz_u}", new_x="LMARGIN", new_y="NEXT")
    else:
        pdf.set_text_color(21, 128, 61)
        pdf.set_x(10)
        pdf.cell(190, 6, "Kritik sakatlik riski tespit edilmedi. Yuksek siddetli yuklemeye uygun.", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)

    # 5. 4 Haftalık Reçete
    pdf.set_text_color(15, 23, 42)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_x(10)
    pdf.cell(190, 8, "5. KISIYE OZEL 4 HAFTALIK ANTRENMAN & NABIZ RECETESI", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_x(10)
    pdf.cell(190, 6, tr_temizle(f"Hedef Nabizlar (Karvonen) -> Zone 2: {veri['z2']} | Zone 4: {veri['z4']} | Zone 5: {veri['z5']}"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(10)
    pdf.cell(190, 6, tr_temizle(f"30-15 IFT Interval Hedefi (%90 Vift): 15 sn'de {veri['ift_m']} metre kosu"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9.5)
    for r in veri['receteler']:
        temiz_r = tr_temizle(r.replace("**", "").replace("`", "").replace("$\\rightarrow$", "->"))
        pdf.set_x(10)
        pdf.multi_cell(190, 5, f"* {temiz_r}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)

    # Bilimsel Kaynakça
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(100, 116, 139)
    pdf.set_x(10)
    pdf.multi_cell(190, 4, "Bilimsel Kaynakca: Mirwald et al. (2002) PHV; Sayers et al. (1999) Jump Power; Bangsbo et al. (2008) Yo-Yo IR1; Buchheit (2008) 30-15 IFT; Plisky et al. (2006) Y-Balance Test.", new_x="LMARGIN", new_y="NEXT")

    return bytes(pdf.output())

st.title("⚡ AtletikRx Pro v3.2 — Dijital Performans & Kinezyoloji Laboratuvarı")
st.caption("7 Modüllü Biyomekanik Tarama • Kırmızı Bayrak Sakatlık Kalkanı • 10 Branş/Mevki Algoritması • Kurumsal PDF Karne")

mod = st.radio(
    "🎯 Kullanım Modu Seçin:",
    ["🔬 Tam Laboratuvar & Akademik Analiz (7 Modül)", "⏱️ Hızlı Saha Taraması", "❤️ Bireysel Sağlık & Başlangıç Reçetesi"],
    horizontal=True
)

with st.sidebar:
    st.header("📋 Sporcu / Birey Veri Girişi")

    with st.expander("Modül 1: Demografik, Biyolojik & Klinik", expanded=True):
        ad = st.text_input("Ad Soyad", "Sporcu Adayı")
        cinsiyet = st.selectbox("Cinsiyet", ["Erkek", "Kadın"])
        yas = st.slider("Kronolojik Yaş", 8, 65, 18)
        spor_yasi = st.number_input("Aktif Spor / Antrenman Yaşı (Yıl)", 0, 30, 4)

    with st.expander("Modül 2: Antropometri & Vücut Kompozisyonu", expanded=False):
        boy = st.number_input("Boy (cm)", 120.0, 225.0, 186.0, step=0.5)
        kilo = st.number_input("Vücut Ağırlığı (kg)", 30.0, 160.0, 76.0, step=0.5)
        oturma = st.number_input("Oturma Yüksekliği (cm)", 60.0, 115.0, 95.0, step=0.5)
        kulac = st.number_input("Kulaç Uzunluğu / Arm Span (cm)", 120.0, 235.0, 194.0, step=0.5)
        boyun = st.number_input("Boyun Çevresi (cm)", 25.0, 55.0, 38.0, step=0.5)
        bel = st.number_input("Bel Çevresi (cm)", 50.0, 150.0, 79.0, step=0.5)
        kalca = st.number_input("Kalça Çevresi (cm)", 60.0, 160.0, 96.0, step=0.5)
        biceps = st.number_input("Biceps Çevresi Fleksiyonda (cm)", 18.0, 55.0, 34.5, step=0.5)
        baldir = st.number_input("Baldır Çevresi (cm)", 22.0, 55.0, 37.5, step=0.5)

    with st.expander("Modül 3: Kuvvet & Patlayıcı Güç", expanded=False):
        cmj = st.number_input("Aktif Dikey Sıçrama - CMJ (cm)", 10.0, 90.0, 46.0, step=0.5)
        sj = st.number_input("Skaut Sıçrama - SJ (cm)", 10.0, 85.0, 43.5, step=0.5)
        dj_yukseklik = st.number_input("Drop Jump Yüksekliği (cm)", 10.0, 80.0, 38.0, step=0.5)
        dj_temas = st.number_input("Drop Jump Yer Temas Süresi (sn)", 0.10, 0.80, 0.22, step=0.01)
        squat_agirlik = st.number_input("Submaksimal Squat Ağırlığı (kg)", 0.0, 300.0, 100.0, step=2.5)
        squat_tekrar = st.slider("Squat Tekrar Sayısı (1RM Tahmini)", 1, 12, 5)
        kavrama_sag = st.number_input("El Kavrama Kuvveti - SAĞ (kg)", 10.0, 95.0, 48.0, step=0.5)
        kavrama_sol = st.number_input("El Kavrama Kuvveti - SOL (kg)", 10.0, 95.0, 45.0, step=0.5)

    with st.expander("Modül 4 & 5: Sürat, Anaerobik & Çeviklik", expanded=False):
        sprint_10m = st.number_input("10m Sprint (sn)", 1.30, 3.50, 1.72, step=0.01)
        test_505 = st.number_input("505 Çeviklik Testi (sn)", 1.80, 4.00, 2.28, step=0.01)
        reaksiyon_ms = st.number_input("Görsel Reaksiyon Zamanı (ms)", 120, 600, 215, step=5)
        rast_pik = st.number_input("Wingate / RAST Pik Güç (Watt)", 200, 1800, 890, step=10)
        rast_min = st.number_input("Wingate / RAST Min Güç (Watt)", 100, 1200, 460, step=10)

    with st.expander("Modül 6: Aerobik & Kardiyorespiratuvar", expanded=False):
        yoyo_m = st.number_input("Yo-Yo IR1 Mesafe (m)", 160, 3600, 1680, step=40)
        v_ift = st.number_input("30-15 IFT Son Hız - Vift (km/sa)", 10.0, 24.0, 18.5, step=0.5)
        rhr = st.number_input("İstirahat Nabzı (bpm)", 38, 115, 58, step=1)
        hrr_1dk = st.number_input("1. Dakika Toparlanma Nabzı Düşüşü (atım)", 5, 65, 24, step=1)

    with st.expander("Modül 7: Kinezyoloji, Mobilite & Y-Denge", expanded=False):
        hop_sag = st.number_input("Tek Bacak Sıçrama - SAĞ (cm)", 50.0, 320.0, 215.0, step=1.0)
        hop_sol = st.number_input("Tek Bacak Sıçrama - SOL (cm)", 50.0, 320.0, 188.0, step=1.0)
        otur_uzan = st.number_input("Otur-Uzan Esneklik (cm)", -20.0, 50.0, 11.0, step=0.5)
        bilek_sag = st.number_input("Ayak Bileği Dorsifleksiyon - SAĞ (cm)", 1.0, 20.0, 10.0, step=0.5)
        bilek_sol = st.number_input("Ayak Bileği Dorsifleksiyon - SOL (cm)", 1.0, 20.0, 7.5, step=0.5)
        ybt_ant_fark = st.number_input("Y-Denge Sağ-Sol Anterior Farkı (cm)", 0.0, 15.0, 4.5, step=0.5)
        ybt_bilesik = st.number_input("Y-Denge Bileşik Skor (%)", 60.0, 120.0, 91.5, step=0.5)
        fms_skor = st.slider("FMS Fonksiyonel Hareket Skoru (/21)", 0, 21, 14)

# --- HESAPLAMALAR ---
bacak_boyu = max(30.0, boy - oturma)
vki = kilo / ((boy / 100) ** 2)
apeks = kulac - boy
bel_kalca = bel / kalca

if cinsiyet == "Erkek":
    phv = -9.236 + (0.0002708 * bacak_boyu * oturma) - (0.001663 * yas * bacak_boyu) + (0.007216 * yas * oturma) + (0.02292 * (kilo / boy) * 100)
    yag_yuzde = max(4.0, 495 / (1.0324 - 0.19077 * math.log10(max(10, bel - boyun)) + 0.15456 * math.log10(boy)) - 450)
else:
    phv = -9.376 + (0.0001882 * bacak_boyu * oturma) + (0.0022 * yas * bacak_boyu) + (0.005841 * yas * oturma) - (0.002658 * yas * kilo) + (0.07693 * (kilo / boy) * 100)
    yag_yuzde = max(8.0, 495 / (1.29579 - 0.35004 * math.log10(max(20, bel + kalca - boyun)) + 0.22100 * math.log10(boy)) - 450)

lbm = kilo * (1 - (yag_yuzde / 100))
endo = round(max(1.0, min(9.0, (yag_yuzde / 4.2))), 1)
mezo = round(max(1.5, min(9.0, ((biceps + baldir) / (boy / 100)) * 0.115)), 1)
hwr = boy / (kilo ** (1/3))
ekto = round(max(1.0, min(9.0, (hwr * 0.732) - 28.58)), 1)

tahmini_1rm = squat_agirlik / (1.0278 - (0.0278 * squat_tekrar)) if squat_tekrar > 1 else squat_agirlik
relatif_1rm = tahmini_1rm / kilo
pik_guc = (60.7 * cmj) + (45.3 * kilo) - 2055
relatif_guc = pik_guc / kilo
eur = cmj / sj if sj > 0 else 1.0
rsi = (dj_yukseklik / 100) / dj_temas if dj_temas > 0 else 1.5
cod_deficit = test_505 - sprint_10m
yorgunluk_indeksi = ((rast_pik - rast_min) / rast_pik) * 100 if rast_pik > 0 else 0
vo2max = (yoyo_m * 0.0084) + 36.4
hr_max = round(208 - (0.7 * yas))
hrr = hr_max - rhr
z2_str = f"{round(rhr + hrr*0.60)}-{round(rhr + hrr*0.70)} bpm"
z4_str = f"{round(rhr + hrr*0.80)}-{round(rhr + hrr*0.90)} bpm"
z5_str = f"{round(rhr + hrr*0.90)}-{hr_max} bpm"
ift_15sn_mesafe = round((v_ift / 3.6) * 15 * 0.90, 1)

lsi_bacak = (min(hop_sag, hop_sol) / max(hop_sag, hop_sol)) * 100
lsi_el = (min(kavrama_sag, kavrama_sol) / max(kavrama_sag, kavrama_sol)) * 100
zayif_bacak = "Sol" if hop_sol < hop_sag else "Sağ"

c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Pik Güç (Sayers)", f"{pik_guc:.0f} W", f"{relatif_guc:.1f} W/kg")
c2.metric("Tahmini 1RM Squat", f"{tahmini_1rm:.0f} kg", f"{relatif_1rm:.2f}x BW")
c3.metric("EUR / RSI", f"{eur:.2f} / {rsi:.2f}", "Elastik & Reaktif")
c4.metric("COD Deficit", f"{cod_deficit:.2f} sn", f"Reaksiyon: {reaksiyon_ms} ms")
c5.metric("VO2max & Vift", f"{vo2max:.1f}", f"Vift: {v_ift} km/sa")
c6.metric("Bacak Simetrisi", f"%{lsi_bacak:.1f}", f"Yağ: %{yag_yuzde:.1f}")

tab1, tab2, tab3, tab4 = st.tabs([
    "🛡️ 1. Sağlık Kalkanı & Reçete",
    "🕸️ 2. Radar & Biyomekanik Profil",
    "🎯 3. 10 Branş & Mevki Eşleşmesi",
    "📄 4. Kurumsal PDF Karne İndir"
])

with tab1:
    st.subheader("🚨 Kırmızı Bayrak & Sakatlık Risk Taraması")
    uyarilar = []
    if lsi_bacak < 90:
        uyarilar.append(f"**Alt Ekstremite Asimetrisi (LSI: %{lsi_bacak:.1f}):** {zayif_bacak} bacak belirgin zayıf (<%90). ÖÇB ve kas yaralanma riski yüksek!")
    if ybt_ant_fark > 4.0 or ybt_bilesik < 94.0:
        uyarilar.append(f"**Y-Denge Kırmızı Bayrağı:** Anterior fark `{ybt_ant_fark} cm` (>4 cm) veya Bileşik Skor `%{ybt_bilesik}` (<%94). Alt ekstremite yaralanma riski 2.5 kat artmış durumda.")
    if otur_uzan < 15 or min(bilek_sag, bilek_sol) < 9.0:
        uyarilar.append(f"**Frenleme & Mobilite Kısıtlılığı:** Otur-uzan (`{otur_uzan} cm`) veya Ayak bileği dorsifleksiyonu (`Sağ:{bilek_sag} / Sol:{bilek_sol} cm`) yetersiz. Hamstring/Aşil zorlanma riski!")
    if fms_skor <= 14:
        uyarilar.append(f"**FMS Hareket Kalitesi Uyarısı ({fms_skor}/21):** Temel hareket paternlerinde asimetri/kompansasyon mevcut.")
    if -0.5 <= phv <= 0.5:
        uyarilar.append(f"**Büyüme Plağı Hassasiyeti (PHV: {phv:+.2f} yıl):** Doruk boy uzama hızı merkezinde. Osgood-Schlatter/Sever riskine karşı şok yüklemeler sınırlandırıldı.")
    if (cinsiyet == "Erkek" and bel_kalca > 0.95) or (cinsiyet == "Kadın" and bel_kalca > 0.85) or hrr_1dk < 12:
        uyarilar.append(f"**Kardiyometabolik & Otonom Toparlanma Uyarısı:** Bel/Kalça Oranı `{bel_kalca:.2f}` veya 1. Dk Toparlanma Nabzı `{hrr_1dk} atım` (<12). Zone 5 yüklemeler ertelendi.")

    if uyarilar:
        for u in uyarilar:
            st.error(u)
    else:
        st.success("✅ **Kırmızı Bayrak Tespit Edilmedi:** Tüm kinezyolojik ve kardiyovasküler testler güvenli aralıkta.")

    st.divider()
    st.subheader("📋 Kişiye Özel 4 Haftalık Antrenman & Sağlık Reçetesi")
    col_n1, col_n2 = st.columns(2)
    col_n1.info(f"**Karvonen Nabız Bölgeleri (HRmax: {hr_max} bpm):**\n- 🟢 Zone 2: `{z2_str}`\n- 🟠 Zone 4: `{z4_str}`\n- 🔴 Zone 5: `{z5_str}`")
    col_n2.info(f"**30-15 IFT Saha Koşu Reçetesi (Vift: {v_ift} km/sa):**\n- %90 Vift Şiddetinde **15 sn koşu mesafen:** **`{ift_15sn_mesafe} metre`**\n- Protokol: 15 sn `{ift_15sn_mesafe}m` koşu / 15 sn pasif dinlenme (2 set x 6 dk).")

    receteler = []
    if lsi_bacak < 90 or ybt_ant_fark > 4.0:
        receteler.append(f"**[FAZ 1 ÖNCELİK - Unilateral Stabilizasyon]:** Ağır çift bacak pliometrikler 3 hafta kapatıldı. Haftada 3 gün **{zayif_bacak} bacak odaklı** Bulgarian Split Squat (3x8 + zayıf tarafa 1 ekstra set) ve Tek Bacak RDL (3x10).")
    if otur_uzan < 15 or min(bilek_sag, bilek_sol) < 9.0:
        receteler.append("**[FAZ 1 ÖNCELİK - Mobilite & Eksantrik Fren]:** Her antrenman başı 15 dk Wall Ankle Mobilization (3x12) + Nordic Hamstring (3x5 kontrollü 4 sn iniş).")
    if eur < 1.06 or rsi < 1.5:
        receteler.append(f"**[Güç-Hız & Reaktif Kuvvet (EUR: {eur:.2f} | RSI: {rsi:.2f})]:** Tendon elastikiyetini geliştirmek için Pogo Jumps & Alçak Engel Sıçramaları (4x6, yer teması <0.20 sn).")
    elif eur > 1.15 or relatif_1rm < 1.4:
        receteler.append(f"**[Maksimal Kuvvet Tabanı (EUR: {eur:.2f} | 1RM: {relatif_1rm:.2f}x)]:** Maksimal kuvvet tabanı geliştirilmeli -> Trap Bar Deadlift / Back Squat (%82 1RM, 4x4).")
    if cod_deficit > 0.45:
        receteler.append(f"**[Çeviklik Frenleme Mekaniği (COD Deficit: {cod_deficit:.2f} sn)]:** 4 sn eksantrik Squat ve 45°-90° keskin duruş drilleri eklendi.")
    if yorgunluk_indeksi > 45:
        receteler.append(f"**[Anaerobik Kapasite & Laktat Toleransı (Yorgunluk: %{yorgunluk_indeksi:.1f})]:** Haftada 2 gün `{ift_15sn_mesafe}m` 30-15 IFT HIIT protokolü eklendi.")
    if not receteler:
        receteler.append("**[Optimum Performans Blok]:** Tüm sistemler dengeli. Branşa özgü maksimal güç ve maç temposu yüklemeleri uygulanabilir.")

    for r in receteler:
        st.markdown(f"✅ {r}")

with tab2:
    c_rad, c_som = st.columns([1.2, 1])
    with c_rad:
        st.subheader("🕸️ 6 Boyutlu Performans & Kinezyoloji Radarı")
        s_guc = min(100, max(20, (relatif_guc / 65) * 100))
        s_surat = min(100, max(20, (2.2 / sprint_10m) * 80))
        s_cevik = min(100, max(20, (0.65 / max(0.25, cod_deficit)) * 65))
        s_aero = min(100, max(20, (vo2max / 62) * 100))
        s_mob = min(100, max(20, ((otur_uzan + 10) / 35) * 100))
        s_sim = min(100, max(20, lsi_bacak))

        kat = ['Patlayıcı Güç', '10m İvmelenme', 'Yön Değiştirme', 'Aerobik Kapasite', 'Mobilite', 'Kas Simetrisi']
        val = [s_guc, s_surat, s_cevik, s_aero, s_mob, s_sim]

        fig = go.Figure(go.Scatterpolar(
            r=val + [val[0]], theta=kat + [kat[0]], fill='toself',
            fillcolor='rgba(0, 212, 255, 0.25)', line=dict(color='#00d4ff', width=2.5)
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100], gridcolor='#333'), bgcolor='#161b22'),
            showlegend=False, paper_bgcolor='rgba(0,0,0,0)', font=dict(color='white'), height=380
        )
        st.plotly_chart(fig, use_container_width=True)

    with c_som:
        st.subheader("🧬 Antropometri & Somatotip Röntgeni")
        st.metric("Heath-Carter Somatotip Kodu", f"{endo} - {mezo} - {ekto}", "Endomorf - Mezomorf - Ektomorf")
        st.write(f"- **Tahmini Vücut Yağ Oranı:** `%{yag_yuzde:.1f}` | **LBM:** `{lbm:.1f} kg`")
        st.write(f"- **Apeks İndeksi:** `{apeks:+.1f} cm` | **PHV:** `{phv:+.2f} yıl`")
        st.write(f"- **El Kavrama Simetrisi:** `%{lsi_el:.1f}` (`Sağ: {kavrama_sag} / Sol: {kavrama_sol} kg`)")

with tab3:
    st.subheader("🎯 Çok Değişkenli Branş ve Mevki Uyumluluk Matrisi")
    s_reak = min(100, max(20, (280 / max(140, reaksiyon_ms)) * 80))
    s_apeks = 92 if apeks >= 5 else (80 if apeks >= 0 else 65)
    s_boy = 92 if boy >= 188 else (78 if boy >= 178 else 65)

    brans_listesi = sorted([
        ("🤾 Hentbol", round(s_guc*0.25 + s_surat*0.20 + s_apeks*0.25 + s_reak*0.15 + s_aero*0.15), "Kaleci (Reaksiyon & Apeks)" if reaksiyon_ms <= 210 else "Oyun Kurucu / Kanat"),
        ("⚽ Futbol", round(s_aero*0.30 + s_surat*0.25 + s_cevik*0.25 + s_guc*0.20), "Bek / Kanat Forvet"),
        ("🏀 Basketbol", round(s_guc*0.25 + s_boy*0.30 + s_apeks*0.20 + s_cevik*0.25), "Şutör Guard / Kısa Forvet"),
        ("🏐 Voleybol", round(s_guc*0.35 + s_boy*0.30 + s_apeks*0.25 + s_reak*0.10), "Smaçör / Pasör Çaprazı"),
        ("⚡ Atletizm (Sprint)", round(s_surat*0.40 + s_guc*0.35 + s_reak*0.25), "100m - 400m Sprint"),
        ("🏃 Atletizm (Mesafe)", round(s_aero*0.60 + (90 if ekto >= 3.5 else 65)*0.40), "1500m - 5000m Dayanıklılık"),
        ("🏊 Yüzme", round(s_apeks*0.35 + s_aero*0.30 + s_mob*0.20 + s_guc*0.15), "Serbest / Kelebek"),
        ("🎾 Tenis", round(s_reak*0.30 + s_cevik*0.30 + s_aero*0.20 + s_apeks*0.20), "Baseline & File Önü"),
        ("🤼 Güreş / Mücadele", round((92 if mezo >= 4.5 else 70)*0.35 + s_guc*0.25 + s_aero*0.20 + s_mob*0.20), "Patlayıcı Kuvvet & İzometrik"),
        ("🏋️ Fonksiyonel Fitness", round(s_guc*0.25 + s_aero*0.25 + (relatif_1rm/2.0*100)*0.25 + s_mob*0.25), "Hibrit Kuvvet-Dayanıklılık")
    ], key=lambda x: min(98, x[1]), reverse=True)

    for b_ad, b_puan, b_mevki in brans_listesi:
        puan_temiz = min(98, max(35, b_puan))
        col_b1, col_b2 = st.columns([2, 1])
        col_b1.markdown(f"**{b_ad} — %{puan_temiz} Uyum**")
        col_b1.progress(puan_temiz / 100)
        col_b2.caption(f"Mevki / Uzmanlık: {b_mevki}")

with tab4:
    st.subheader("📄 Kurumsal PDF Performans & Sağlık Karnesi")
    st.write("Aşağıdaki butona basarak sporcuya, veliye veya kulüp yönetimine doğrudan gönderebileceğin **kurumsal PDF raporunu** indirebilirsin.")
    
    pdf_verisi = {
        "ad": ad, "yas": yas, "cinsiyet": cinsiyet, "spor_yasi": spor_yasi,
        "boy": boy, "kilo": kilo, "vki": vki, "apeks": apeks, "phv": phv,
        "yag": yag_yuzde, "somatotip": f"{endo} - {mezo} - {ekto}",
        "pik_guc": pik_guc, "rel_guc": relatif_guc, "1rm": tahmini_1rm,
        "eur": eur, "rsi": rsi, "s10": sprint_10m, "cod": cod_deficit, "reak": reaksiyon_ms,
        "vo2": vo2max, "vift": v_ift, "fi": yorgunluk_indeksi,
        "lsi": lsi_bacak, "ybt": ybt_bilesik, "branslar": brans_listesi,
        "uyarilar": uyarilar, "receteler": receteler,
        "z2": z2_str, "z4": z4_str, "z5": z5_str, "ift_m": ift_15sn_mesafe
    }
    pdf_bytes = pdf_olustur(pdf_verisi)
    st.download_button(
        label="📥 Kurumsal PDF Karneyi İndir (.pdf)",
        data=pdf_bytes,
        file_name=f"AtletikRx_Karne_{tr_temizle(ad).replace(' ', '_')}.pdf",
        mime="application/pdf",
        type="primary"
    )