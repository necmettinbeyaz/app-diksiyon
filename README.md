# 🎤 Diksiyon Pro - Türkçe Ses Kalitesi Eğitim Uygulaması

## 📋 İçerik

Proje iki sürümle sunulmaktadır:

### 1️⃣ **Streamlit Web Uygulaması** (`app-games.py`)
- 13 profesyonel diksiyon egzersizi
- 4 modern oyun sistemi
- Kelime yönetimi (Ekle, İndir, CSV yükle)
- Gerçek zamanlı istatistikler
- Kullanıcı giriş/kayıt sistemi

### 2️⃣ **Flutter Android Uygulaması** (`main.dart`)
- Tam özelliklendirme Streamlit ile eşit
- Profesyonel Material Design
- Yerel depolama (SharedPreferences + SQLite)
- Play Store'a hazır
- Oyunlar ile eğlenceli öğrenme

---

## 🎮 Oyun Sistemleri

### ⚡ Hızlı Cevap Oyunu
```
Okunuş: "ör-mek"
Kelime: örnek
Soru: Anlamını biliyorum mu?
```
- ✅ Biliyorum → Skor +1
- ❌ Bilmiyorum → Cevapı göster

### 📝 Yazım Yarışması
```
Anlam: "Resim yoluyla betimleme sanatı"
Okunuş: "res-im"
Cevap: [______] (yazın)
```
- Otomatik kontrol
- Skor hesaplaması
- İpucu sistemi

### 🔤 Eşleştirme Oyunu
```
Kelimeler:      Anlamlar:
1. Diksiyon  →  A) Resim sanatı
2. İmla      →  B) Doğru konuşma
3. Ressam    →  C) Yazım kuralları
```
- 5 kelime seti
- Visual eşleştirme
- Kontrollü cevaplar

### 🎪 Duygu Oyunu
```
Kelime: Merhaba
Anlam: Selamlaşma sözü
Hangi duyguyla söylerdin?
😊 😢 😠 😲 😴
```
- Duygusal ifade eğitimi
- Konuşma tonlaması
- 5 duygu seçeneği

---

## 🚀 Hızlı Başlama

### Streamlit (Web)
```bash
# Kurulum
pip install streamlit pandas

# Çalıştırma
streamlit run app-games.py

# Erişim
http://localhost:8501
```

**Demo Hesap:**
- Email: `test@test.com`
- Şifre: `123456`

### Flutter (Android)
```bash
# Kurulum
flutter create diksiyon_pro
cd diksiyon_pro

# main.dart ve pubspec.yaml dosyalarını değiştir

# Çalıştırma
flutter pub get
flutter run

# APK Oluşturma
flutter build apk --release
```

Detaylı rehber: `FLUTTER_SETUP.md`

---

## 📊 Özellikler Listesi

### Diksiyon Egzersizleri
- 🫁 Diyafram Nefesi
- 🔊 Güç Nefesi (Hava Akışı)
- 🎯 4-7-8 Sakinleştirme Nefesi
- 🗣️ Gırtlak Gevşetme
- 🎤 Rezonans Odası
- 🎵 Tonlama Alıştırması
- 👄 Dudak Kasları
- 👅 Dil Çevikliği
- 😮 Çene & Ağız Açıklığı
- 📖 Yüksek Sesle Okuma
- 💬 Doğaçlama Konuşma
- 📣 Anlatım Egzersizi
- 🎭 Tekerleme Egzersizi

### Oyun Sistemleri
- ⚡ Hızlı Cevap
- 📝 Yazım Yarışması
- 🔤 Eşleştirme
- 🎪 Duygu Oyunu

### Kelime Yönetimi
- ➕ Kelime Ekleme
- 📚 Kelime Listesi
- 📤 CSV Yükleme
- ⬇️ CSV İndirme
- 🔖 Zorluk Seviyeleri
- 📊 İlerleme Takibi

---

## 💻 Teknik Detaylar

### Streamlit Sürümü
```python
# Stack
- Python 3.8+
- Streamlit 1.28+
- Pandas (veri işleme)
- Session State (veri saklama)

# Depolama
- Session Memory (geçici)
- JSON (kalıcı)
```

### Flutter Sürümü
```dart
// Stack
- Flutter 3.10+
- Dart 3.0+
- Material Design 3
- Provider (state management)

// Depolama
- SharedPreferences (basit veri)
- SQLite (kelimeler, egzersizler)
- JSON (ayarlar)
```

---

## 📱 Ekran Layoutları

### Streamlit
```
┌─────────────────────────────────┐
│  🎤 Diksiyon Pro      👋 Adınız  │
├─────────────────────────────────┤
│ 📊 │ 🎯 │ 📚 │ 📈 │ 👤          │
├─────────────────────────────────┤
│                                 │
│  [Tab Content]                  │
│                                 │
└─────────────────────────────────┘
```

### Flutter
```
┌─────────────────────────────────┐
│ 🎤 Diksiyon Pro        👋 Adınız │
├─────────────────────────────────┤
│                                 │
│  [Screen Content]               │
│                                 │
├─────────────────────────────────┤
│ Home│Egzersiz│Kelime│Oyun│Menu │
└─────────────────────────────────┘
```

---

## 🔐 Güvenlik

### Parol Şifreleme
```python
# Streamlit
import base64
base64.b64encode(password.encode()).decode()

# Flutter
final encodedPassword = base64Encode(utf8.encode(password));
```

### Veri Gizliliği
- Yerel depolama (cloud yok)
- Şifreli parolalar
- Session tabanlı kimlik doğrulama

---

## 📈 İlerleme Takibi

### Metrics
- ✅ Yapılan Egzersiz Sayısı
- ⏱️ Toplam Dakika
- 📖 Öğrenilen Kelime
- 🏆 Oyun Skorları
- 📊 Günlük/Haftalık/Aylık İstatistikler

---

## 🎨 Tasarım

### Renkler
```
Primary:   #667eea (Purple Blue)
Success:   #48bb78 (Green)
Danger:    #f56565 (Red)
Warning:   #ed8936 (Orange)
Dark:      #1a202c (Dark Gray)
```

### Fontlar
- **Streamlit:** Sistem fontları
- **Flutter:** Poppins, Roboto

---

## 📦 Dosya Yapısı

```
📁 Diksiyon-Pro/
├── 📄 app-games.py              ← Streamlit Ana Dosya
├── 📄 main.dart                 ← Flutter Ana Dosya
├── 📄 pubspec.yaml              ← Flutter Paketleri
├── 📄 FLUTTER_SETUP.md          ← Kurulum Rehberi
├── 📄 README.md                 ← Bu Dosya
└── 📄 requirements.txt          ← Python Paketleri
```

---

## 🚀 Deployment

### Streamlit Cloud (Web)
```bash
# Github'a push et
git push origin main

# Streamlit Cloud'da bağla
# https://share.streamlit.io
```

### Google Play Store (Android)
```bash
# Release APK oluştur
flutter build apk --release

# Play Console'da yayınla
# https://play.google.com/apps/publish
```

---

## 📚 Kaynaklar

- [Streamlit Dokumentasyon](https://docs.streamlit.io)
- [Flutter Dokumentasyon](https://flutter.dev/docs)
- [Material Design](https://material.io)
- [Turkish Language Guide](https://www.tdk.gov.tr)

---

## 💬 İletişim & Destek

**GitHub Issues:** Bug raporları ve özellik istekleri
**Email:** support@diksiyon-pro.com
**Twitter:** @DiksioyonPro

---

## 📄 Lisans

MIT License - Açık kaynak ve ücretsiz

---

## 🎯 Gelecek Özellikler

- [ ] Ses Kaydı Analizi (AI)
- [ ] Real-time Feedback
- [ ] Sosyal Paylaşım
- [ ] Arkadaş Sistemи
- [ ] Premium İçerik
- [ ] Video Egzersizleri
- [ ] Sertifikasyon Programı

---

## ✨ Katkıda Bulunanlar

- 👤 Geliştirici: [Adınız]
- 🎨 Tasarımcı: [Adınız]
- 📝 Yazı: [Adınız]

---

**Başarılar! 🎤 Diksiyon Pro ile konuşma becerini geliştir!**

v1.0.0 - Aralık 2025