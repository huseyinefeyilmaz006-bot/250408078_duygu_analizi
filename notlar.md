# Geliştirme Notları (NOTLAR.md)

**Hazırlayan:** Hüseyin Efe Yılmaz (250408078)  
**Kurum:** Ostim Teknik Üniversitesi  

## 1. Geliştirme ve Hata Çözüm Süreci
- **Windows Uzun Yol Sınırı:** `streamlit` kurulumu sırasında 260 karakter sınırı (`OSError: [Errno 2]`) ile karşılaşıldı. Windows `LongPathsEnabled` ayarı aktifleştirilerek kurulum tamamlandı.
- **VS Code Import Uyarıları:** Pylance uyarıları (`reportMissingImports`) doğru Python 3.12 yorumlayıcısı seçilerek giderildi.
- **Model Güncellemesi (404 Hatası):** İlk aşamada `gemini-2.5-flash` modeli yeni kullanıcılara kapatıldığı için `404` hatası alındı. Kod `gemini-3.5-flash-lite` modeline güncellendi ve uygulama sorunsuz çalıştı.
- **Güvenlik:** `.env` dosyası `.gitignore` içine eklenerek API anahtarının GitHub'a yüklenmesi engellendi.

## 2. Test Sonuçları Özeti
5 farklı tipte Türkçe cümle test edildi (açık olumlu, açık olumsuz, nesnel/nötr, ironik, karışık/eleştirel).
- Model **1, 2 ve 3.** örnekleri doğru ve yüksek güvenle (`EMİN`) sınıflandırdı.
- **4. örnekteki ironiyi** (*"Yine harika bir iş çıkarmışsınız, 3 saat bekledim!"*) doğru yakalayarak **Negatif** olarak etiketledi.
- **5. örnekte** (*"Fena değil ama biraz daha iyi olabilirdi."*) hafif eleştirel/karışık anlam bulunmasına rağmen **Nötr** ve **EMİN** çıktısı verdi.

## 3. Bilinen Sınırlılıklar
- LLM tarafından döndürülen `"emin"` / `"emin değil"` değeri matematiksel bir olasılık değil, modelin kendi öz-değerlendirmesidir.
- Ücretsiz API sürümünde dakikalık/günlük istek limitleri (`429`) ve model sürümlerinin zamanla kullanımdan kaldırılması (`404`) gibi dış servis bağımlılıkları mevcuttur.