# 🫀 Kalp Hastalığı Risk Tahmini (Machine Learning)

Bu proje, klinik ölçümleri (yaş, kan basıncı, kolesterol vb.) analiz ederek bir bireyin kalp hastalığı riskini tahmin eden bir **Sınıflandırma (Classification)** modelidir.

## 🎯 Projenin Amacı
Geleneksel tıbbi test sonuçlarını makine öğrenmesi algoritmalarıyla işleyerek, potansiyel sağlık risklerini erkenden tespit etmeye yardımcı olacak bir karar destek mekanizması oluşturmaktır.

## 🧠 Teknik Özellikler
- **Model:** Lojistik Regresyon (Logistic Regression) kullanılarak %85+ doğruluk elde edilmiştir.
- **Veri İşleme:** Veriler `StandardScaler` ile normalize edilmiş, özellik mühendisliği (Feature Engineering) ile yeni sağlık indeksleri oluşturulmuştur.
- **Tahmin Parametreleri:** Yaş, Cinsiyet, Göğüs Ağrısı Tipi, Kan Basıncı, Kolesterol, Maksimum Kalp Hızı ve Tıkalı Damar Sayısı.



## 🛠️ Kullanılan Teknolojiler
- **Python:** Veri analizi ve modelleme.
- **Scikit-Learn:** Makine öğrenmesi hattı (Pipeline).
- **Streamlit:** Kullanıcı dostu, interaktif web dashboard.
- **Joblib:** Modelin ve yardımcı nesnelerin paketlenmesi.

## 🚀 Kurulum ve Çalıştırma

1. **Kütüphaneleri Yükleyin:**
   ```bash
   pip install -r requirements.txt

2. **Uygulamayı Başlatın**

streamlit run app.py

⚠️ Yasal Uyarı: Bu uygulama sadece eğitim ve bilgilendirme amaçlıdır. Kesinlikle bir doktor teşhisi yerine geçmez.