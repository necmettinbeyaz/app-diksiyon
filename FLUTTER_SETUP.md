# 📱 Flutter Android Uygulaması Kurulum Rehberi

## 🚀 Hızlı Başlangıç

### Adım 1: Flutter Kurulumu
```bash
# Flutter'ı indir (https://flutter.dev)
# Klasöre ekle

# Windows:
flutter --version

# Mac/Linux:
flutter --version
```

### Adım 2: Android Studio Kurulumu
1. Android Studio indir (https://developer.android.com/studio)
2. Kur
3. SDK'ları indir (Tools → SDK Manager)

### Adım 3: Projeyi Oluştur
```bash
# Yeni Flutter projesi
flutter create diksiyon_pro

# Klasöre gir
cd diksiyon_pro

# main.dart dosyasını değiştir (sağlanan kodu kopyala)
```

### Adım 4: Bağımlılıkları Yükle
```bash
# pubspec.yaml dosyasındaki paketleri yükle
flutter pub get
```

### Adım 5: Emülatör Başlat
```bash
# Emülatörü aç (Android Studio → Tools → AVD Manager)
# VEYA

# Aygıtı bağla (USB Debugging aktif)

# Çalıştır
flutter run
```

---

## 📁 Proje Yapısı

```
diksiyon_pro/
├── lib/
│   ├── main.dart              # Ana dosya (sağlanan kodu buraya kopyala)
│   ├── screens/
│   │   ├── auth_screen.dart
│   │   ├── home_screen.dart
│   │   └── games_screen.dart
│   ├── models/
│   │   ├── user.dart
│   │   ├── word.dart
│   │   └── exercise.dart
│   └── services/
│       ├── storage_service.dart
│       └── game_service.dart
├── assets/
│   ├── images/
│   ├── fonts/
│   └── animations/
├── android/
├── ios/
├── pubspec.yaml               # Paketler (sağlanan versiyonu kullan)
└── README.md
```

---

## 🎮 Oyunlar

### ⚡ Hızlı Cevap
- Kelime okunuşu gösterilir
- Anlamını tahmin etmeye çalış
- Doğru/Yanlış seçim yap

### 📝 Yazım Yarışması
- Anlam ve okunuş gösterilir
- Kelimeyi yazın
- Otomatik kontrol

### 🔤 Eşleştirme
- Kelimeleri anlamlarıyla eşleştir
- 5 kelime ile oluşturulan set
- Tüm eşleştirmeleri göster

### 🎪 Duygu Oyunu
- Kelimeyi hangi duyguyla söylerdin?
- 5 seçenek: Mutlu, Üzgün, Öfkeli, Şaşkın, Bıkkın

---

## 🔧 Geliştirme

### Android APK Oluştur
```bash
# Debug APK
flutter build apk --debug

# Release APK (yayınlamak için)
flutter build apk --release

# APK şu adreste: build/app/outputs/flutter-apk/app-release.apk
```

### iOS İnşası (Mac gerekli)
```bash
flutter build ios
```

### Web Sürümü
```bash
flutter build web
```

---

## 📱 Android Uyumluluğu

- **Min SDK:** Android 5.0+ (API 21)
- **Target SDK:** Android 13+ (API 33)
- **Dil:** Turkish + English

---

## 🎨 Renkler & Tasarım

```dart
// Primary Color
Color.fromARGB(255, 102, 126, 234) // #667eea

// Success
Color.fromARGB(255, 72, 187, 120) // #48bb78

// Danger
Color.fromARGB(255, 245, 101, 101) // #f56565

// Warning
Color.fromARGB(255, 237, 137, 54) // #ed8936
```

---

## 🔐 Güvenlik

### Local Storage
```dart
// Parolalar şifrelenmiş olarak saklanır
import 'package:shared_preferences/shared_preferences.dart';

final prefs = await SharedPreferences.getInstance();
prefs.setString('password', encryptPassword(password));
```

### API Entegrasyonu (Opsiyonel)
```dart
// Backend bağlantısı için
const apiUrl = 'https://api.diksiyon-pro.com';

// JWT Token
String token = await getToken();
```

---

## 📊 Veri Tabanı

### SQLite (Local)
```dart
import 'package:sqflite/sqflite.dart';

// Kelimeler tablosu
CREATE TABLE words (
  id INTEGER PRIMARY KEY,
  word TEXT,
  pronunciation TEXT,
  meaning TEXT,
  difficulty TEXT,
  status TEXT,
  dateAdded TEXT
)
```

---

## 🚀 Play Store'a Yayınlama

### 1. Google Play Developer Hesabı
- https://play.google.com/apps/publish adresine git
- Kayıt ol ($25 ödeme)

### 2. Release APK Hazırla
```bash
flutter build apk --release
```

### 3. Uygulama Bilgileri Doldur
- Uygulama ismi, açıklaması
- Kategorisi: Eğitim
- İçerik derecelendirmesi
- Gizlilik politikası

### 4. APK Yükle
- Play Console → APK Yönetimi
- Release APK yükle
- Test et → Yayınla

---

## 📋 Checklist

- [ ] Flutter kuruldu
- [ ] Android SDK kuruldu
- [ ] main.dart dosyası kopyalandı
- [ ] pubspec.yaml kopyalandı
- [ ] Paketler yüklendi (`flutter pub get`)
- [ ] Emülatör çalışıyor
- [ ] Uygulama çalıştı (`flutter run`)
- [ ] Oyunlar test edildi
- [ ] APK oluşturuldu
- [ ] Play Store hesabı açıldı

---

## 🐛 Sorun Giderme

### "Flutter not found"
```bash
# Flutter'ı PATH'e ekle
# Windows: Sistem Özellikleri → Ortam Değişkenleri
# Mac/Linux: nano ~/.bashrc
```

### "SDK location not found"
```bash
# Android/local.properties dosyasını oluştur:
sdk.dir=/path/to/android/sdk
```

### "build/app klasörü boş"
```bash
flutter clean
flutter pub get
flutter build apk --debug
```

### Emülatör hava almıyor
```bash
flutter emulators
flutter emulators launch Pixel_5_API_31
```

---

## 📚 Kaynaklar

- [Flutter Dokumentasyon](https://flutter.dev/docs)
- [Google Play Console](https://play.google.com/apps/publish)
- [Dart Dili](https://dart.dev)
- [Firebase Entegrasyonu](https://firebase.google.com)

---

## 💬 İletişim

- GitHub: https://github.com/yourusername/diksiyon-pro
- Email: support@diksiyon-pro.com
- Twitter: @Diksiyon_Pro

---

**Başarılar! 🎤** Uygulamayı Play Store'da yayınladığında bize haber ver!