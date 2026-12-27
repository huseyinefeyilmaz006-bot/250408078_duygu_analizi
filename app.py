import json
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# .env dosyasındaki GEMINI_API_KEY değişkenini sisteme yükler
load_dotenv()

# Sayfa ayarları
st.set_page_config(page_title="Türkçe Duygu Analizi", page_icon="🔍")
st.title("Türkçe Duygu Analizi")
st.write("Bir metin girin; model duyguyu ve güven düzeyini analiz etsin.")

# API anahtarını ortam değişkeninden oku (koda gömülmez)
api_key = os.getenv("GEMINI_API_KEY")

# Kullanıcıdan metin alma alanı
metin = st.text_area(
    "Analiz edilecek metin:",
    height=120,
    placeholder="Örn: Bugün hava çok güzel ama trafik biraz yorucuydu.",
)

if st.button("Analiz Et"):
    # 1. Boş girdi kontrolü
    if not metin.strip():
        st.warning("Lütfen analiz edilecek bir metin girin.")
        st.stop()

    # 2. API anahtarı kontrolü
    if not api_key:
        st.error("API anahtarı bulunamadı! Lütfen .env dosyasına GEMINI_API_KEY ekleyin.")
        st.stop()

    # İstemciyi başlat
    client = genai.Client(api_key=api_key)

    # Modele gönderilecek net talimat (Prompt)
    prompt = f"""
    Aşağıdaki Türkçe metnin duygusunu analiz et.
    Sadece şu JSON formatında yanıt ver, başka hiçbir metin ekleme:
    {{
      "duygu": "Pozitif" | "Negatif" | "Nötr",
      "guven": "emin" | "emin değil",
      "gerekce": "Kısa tek cümlelik açıklama"
    }}

    Metin: "{metin}"
    """

    try:
        with st.spinner("Analiz ediliyor..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
                config={
                    "response_mime_type": "application/json",  # Kesin JSON çıktısı zorlar
                    "temperature": 0.2,  # Düşük değer = daha tutarlı sonuç
                },
            )

        # 3. Boş yanıt kontrolü
        if not response.text:
            st.error("Modelden boş yanıt döndü. Lütfen tekrar deneyin.")
            st.stop()

        # JSON metnini Python sözlüğüne (dict) çevir
        veri = json.loads(response.text)
        duygu = veri.get("duygu", "Bilinmiyor")
        guven = veri.get("guven", "emin değil").lower()
        gerekce = veri.get("gerekce", "")

        # Sonuçları ekranda göster
        st.subheader("Sonuç")
        col1, col2 = st.columns(2)
        col1.metric("Duygu", duygu)
        col2.metric("Güven Düzeyi", guven.upper())
        st.write(f"**Gerekçe:** {gerekce}")

        # 4. Güven düşükse uyarı ver (Ödev şartı)
        if guven != "emin":
            st.warning("⚠️ Emin değilim! Metin belirsiz, ironik veya karışık duygular içeriyor olabilir.")

    # 5. API Hata Yönetimi (429 Limit, Anahtar Hatası vb.)
    except errors.APIError as e:
        if e.code == 429:
            st.error("Hata 429: İstek limitine ulaşıldı. Lütfen biraz bekleyip tekrar deneyin.")
        elif e.code in (400, 401, 403):
            st.error("API Anahtarı Hatası: Anahtarınız geçersiz veya yetkisiz. Kontrol edin.")
        else:
            st.error(f"API Hatası ({e.code}): {e.message}")
    except json.JSONDecodeError:
        st.error("Model yanıtı beklenen JSON formatında gelmedi.")
    except Exception as e:
        st.error(f"Beklenmeyen bir hata oluştu: {e}")