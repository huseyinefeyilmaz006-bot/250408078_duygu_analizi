# Türkçe Duygu Analizi Uygulaması

Python, Streamlit ve Google Gemini API (`gemini-3.5-flash-lite`) kullanılarak geliştirilmiş Türkçe duygu analizi web uygulamasıdır. Girilen metnin duygusunu (`Pozitif`, `Negatif`, `Nötr`), güven düzeyini (`emin`, `emin değil`) ve tek cümlelik gerekçesini JSON formatında döndürür.

## Kurulum ve Çalıştırma

1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt