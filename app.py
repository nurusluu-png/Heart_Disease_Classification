import streamlit as st
import joblib
import pandas as pd
import numpy as np

# 1. Model ve Paketi Yükle
p = joblib.load("kalp_modeli_paketi.pkl")
model, scaler, features = p["model"], p["scaler"], p["features"]

st.title("🫀 Kalp Sağlığı Analizi")

# 2. Girişler (Kullanıcı dostu metinlerle)
c1, c2 = st.columns(2)
age = c1.slider("Yaş", 30, 80, 50)
sex = c1.selectbox("Cinsiyet", ["Erkek", "Kadın"])

# Göğüs ağrısı seçeneklerini metin olarak gösteriyoruz
cp_text = c1.selectbox("Göğüs Ağrısı Tipi", 
                       ["Tipik Angina", "Atipik Angina", "Angina Olmayan", "Asemptomatik"])

bps = c2.number_input("Kan Basıncı", value=120)
chol = c2.number_input("Kolesterol", value=200)
hr = c2.slider("Maks. Kalp Hızı", 70, 210, 150)
ca = st.selectbox("Tıkalı Damar Sayısı", [0, 1, 2, 3, 4])

if st.button("RİSKİ HESAPLA"):
    # Metinleri arka planda sayısal değerlere (0,1,2,3) çeviriyoruz
    cp_map = {"Tipik Angina": 0, "Atipik Angina": 1, "Angina Olmayan": 2, "Asemptomatik": 3}
    cp_val = cp_map[cp_text]
    s_val = 1 if sex == "Erkek" else 0
    
    # Tüm özellikleri (13 temel + 6 yeni) tek listede birleştir
    row = [age, s_val, cp_val, bps, chol, 0, 0, hr, 0, 1.0, 1, ca, 2, 
           chol/age, hr-bps, hr/(220-age), (bps*chol)/1000, (age*bps*(ca+1))/100, 1.0]
    
    # Tahmin
    df = pd.DataFrame([row], columns=features)
    prob = model.predict_proba(scaler.transform(df))[0]
    
    st.divider()
    if prob[0] > 0.5:
        st.error(f"⚠️ Yüksek Risk Tespit Edildi! (Güven: %{prob[0]*100:.1f})")
    else:
        st.success(f"✅ Düşük Risk Grubu. (Güven: %{prob[1]*100:.1f})")