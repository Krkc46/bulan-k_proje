<div align="center">

# 🔥 Akıllı Orman Yangını Risk Değerlendirme Sistemi

### Bulanık Mantık (Fuzzy Logic) Tabanlı Çevre Güvenlik Sistemi

*Bulanık Mantık Dersi — Dönem Projesi*

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?logo=flask)
![scikit--fuzzy](https://img.shields.io/badge/scikit--fuzzy-Fuzzy%20Logic-orange)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Plotting-11557C?logo=matplotlib)
![Status](https://img.shields.io/badge/Status-Tamamlandı-brightgreen)

</div>

---

## 🎯 Proje Özeti

Bu proje; **sıcaklık, nem, rüzgâr, bitki kuruluğu, güneş radyasyonu** ve **insan etkileşim faktörü** olmak üzere altı çevresel parametreyi girdi olarak alıp, **Mamdani tipi bulanık çıkarım** ve **Centroid durulaştırma** yöntemiyle **0–100 arası bir Yangın Riski Skoru** üreten modern bir web uygulamasıdır.

Sistem; 16 adet uzman-tabanlı IF-THEN kuralı, dinamik üyelik fonksiyonu grafikleri ve hangi kuralın hangi etki gücüyle aktifleştiğini gösteren şeffaf bir çıkarım motoru sunar. Premium Glassmorphism arayüzü ile dönem projesi gereksinimlerini eksiksiz karşılar.

---

## 📑 İçindekiler

- [🚀 Özellikler](#-özellikler)
- [🧠 Sistem Mimarisi](#-sistem-mimarisi)
- [🔢 Giriş ve Çıkış Değişkenleri](#-giriş-ve-çıkış-değişkenleri)
- [🧮 Örnek Bulanık Kurallar](#-örnek-bulanık-kurallar)
- [🖼️ Üyelik Fonksiyonu Grafikleri](#️-üyelik-fonksiyonu-grafikleri)
- [⚙️ Kurulum](#️-kurulum)
- [▶️ Çalıştırma](#️-çalıştırma)
- [📂 Proje Dosya Yapısı](#-proje-dosya-yapısı)
- [🧩 Kullanılan Teknolojiler](#-kullanılan-teknolojiler)
- [📊 Akademik Proje Raporu](#-akademik-proje-raporu)
- [👤 Geliştirici](#-geliştirici)

---

## 🚀 Özellikler

- ✅ **6 girişli Bulanık Çıkarım Sistemi (FIS)** — Mamdani modeli
- ✅ **16 adet uzman-temelli IF-THEN kuralı** — sezgisel ve fiziksel olarak anlamlı
- ✅ **Centroid (Ağırlık Merkezi) durulaştırma** yöntemi
- ✅ **Aktif kural listesi** — hangi kuralın hangi etki gücüyle (firing strength) tetiklendiği anlık görüntülenir
- ✅ **Üyelik fonksiyonu grafikleri** otomatik olarak Matplotlib ile üretilir, base64 ile arayüze gömülür
- ✅ **Modern Glassmorphism arayüz** — neumorphic kartlar, mesh gradient arka plan, micro-animasyonlar
- ✅ **Anlık hesaplama** — slider'larla parametre girişi, AJAX ile saniyeler içinde sonuç
- ✅ **Risk seviyesine göre dinamik tema rengi** — yeşilden kırmızıya geçişli görsel uyarı
- ✅ **Tam Türkçe arayüz**

---

## 🧠 Sistem Mimarisi

```mermaid
flowchart LR
    A[Kullanıcı Girdileri<br/>6 Slider] --> B[Bulanıklaştırma<br/>Fuzzification]
    B --> C[Kural Motoru<br/>16 IF-THEN]
    C --> D[Birleştirme<br/>Aggregation]
    D --> E[Durulaştırma<br/>Centroid]
    E --> F[Risk Skoru<br/>0-100]
    F --> G[Web Arayüzü<br/>Grafik + Aktif Kurallar]
```

**Akış:** Slider değerleri → `scikit-fuzzy` Antecedent'lerine atanır → 16 kural değerlendirilir → çıkış üyelik fonksiyonları birleştirilir → Centroid yöntemiyle skor üretilir → Matplotlib ile grafik çizdirilip Base64 olarak istemciye gönderilir.

---

## 🔢 Giriş ve Çıkış Değişkenleri

### Giriş Değişkenleri (Antecedents)

| # | Değişken | Birim | Aralık | Dilsel Etiketler |
|---|----------|-------|--------|------------------|
| 1 | Sıcaklık | °C | 0 – 50 | Düşük, Normal, Yüksek |
| 2 | Nem Oranı | % | 0 – 100 | Düşük, Normal, Yüksek |
| 3 | Rüzgâr Hızı | km/h | 0 – 100 | Hafif, Orta, Şiddetli |
| 4 | Bitki Kuruluk Oranı | % | 0 – 100 | Düşük, Orta, Yüksek |
| 5 | Güneş Radyasyonu | W/m² | 0 – 1000 | Zayıf, Orta, Güçlü |
| 6 | İnsan Etkileşim Faktörü | 0–10 | 0 – 10 | Düşük, Orta, Yüksek |

### Çıkış Değişkeni (Consequent)

| Değişken | Aralık | Dilsel Etiketler |
|----------|--------|------------------|
| **Yangın Riski Skoru** | 0 – 100 | Çok Düşük, Düşük, Orta, Yüksek, **Kritik** |

> Tüm üyelik fonksiyonları, hesaplama hızı ve yorumlanabilirlik avantajı sağladığı için **üçgensel (`trimf`)** olarak tanımlanmıştır.

---

## 🧮 Örnek Bulanık Kurallar

Sistemde tanımlı 16 kuraldan öne çıkanlar:

```text
Kural 1 :  EĞER Sıcaklık YÜKSEK   VE Nem DÜŞÜK    VE Rüzgâr ŞİDDETLİ   →  Risk = KRİTİK
Kural 2 :  EĞER Sıcaklık YÜKSEK   VE Kuruluk YÜKSEK VE İnsan YÜKSEK    →  Risk = KRİTİK
Kural 4 :  EĞER Sıcaklık DÜŞÜK    VE Nem YÜKSEK   VE Kuruluk DÜŞÜK     →  Risk = ÇOK DÜŞÜK
Kural 5 :  EĞER Rüzgâr ŞİDDETLİ   VE Kuruluk YÜKSEK VE Radyasyon GÜÇLÜ →  Risk = KRİTİK
```

> 🔎 16 kuralın tamamı ve gerekçeleri için **[Proje_Raporu.md](Proje_Raporu.md)** dosyasının *Kural Tabanı* bölümüne bakabilirsiniz.

---

## 🖼️ Üyelik Fonksiyonu Grafikleri

Sistemde her giriş ve çıkış değişkeni için üçgensel üyelik fonksiyonları otomatik olarak Matplotlib ile çizdirilir.

| Sıcaklık | Nem Oranı | Rüzgâr Hızı |
|:---:|:---:|:---:|
| ![Sıcaklık](images/sicaklik.png) | ![Nem](images/nem.png) | ![Rüzgâr](images/ruzgar.png) |
| **Bitki Kuruluğu** | **Güneş Radyasyonu** | **İnsan Faktörü** |
| ![Kuruluk](images/kuruluk.png) | ![Radyasyon](images/radyasyon.png) | ![İnsan](images/insan.png) |

### Çıkış Üyelik Fonksiyonu

<div align="center">

![Yangın Riski Çıkış](images/cikis.png)

</div>

---

## ⚙️ Kurulum

> **Gereksinim:** Python 3.10+ kurulu olmalıdır.

### 1) Projeyi indirin veya klonlayın

```bash
cd C:\Users\karak\Desktop\iklimsimulasyon
```

### 2) Sanal ortam oluşturun (önerilir)

**PowerShell (Windows):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Bash (Linux/macOS):**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Bağımlılıkları kurun

```bash
pip install -r requirements.txt
```

---

## ▶️ Çalıştırma

```bash
python app.py
```

Sunucu başlatıldıktan sonra tarayıcınızdan açın:

🌐 **http://localhost:5000**

Slider'ları hareket ettirin, **"Analiz Et ve Hesapla"** butonuna basın — risk skoru, çıkış grafiği ve aktif kurallar anında ekrana gelecektir.

---

## 📂 Proje Dosya Yapısı

```
iklimsimulasyon/
│
├── app.py                  # Flask backend + scikit-fuzzy çıkarım motoru
├── requirements.txt        # Python bağımlılıkları
├── README.md               # Bu dosya
├── Proje_Raporu.md         # Akademik rapor (detaylı analiz)
│
├── templates/
│   └── index.html          # Glassmorphism web arayüzü
│
└── images/                 # Üyelik fonksiyonu grafikleri (PNG)
    ├── sicaklik.png
    ├── nem.png
    ├── ruzgar.png
    ├── kuruluk.png
    ├── radyasyon.png
    ├── insan.png
    └── cikis.png
```

---

## 🧩 Kullanılan Teknolojiler

| Katman | Teknoloji | Görev |
|--------|-----------|-------|
| **Backend** | Python 3, Flask | Web sunucusu & REST endpoint'leri |
| **Bulanık Motor** | scikit-fuzzy | Antecedent / Consequent / Rule yönetimi |
| **Sayısal İşlem** | NumPy, SciPy | Üyelik fonksiyonu hesaplamaları |
| **Görselleştirme** | Matplotlib | Üyelik & çıktı grafikleri |
| **Frontend** | HTML5 / CSS3 / Vanilla JS | Glassmorphism arayüz, AJAX |
| **Yardımcı** | NetworkX | scikit-fuzzy bağımlılığı |

---

## 📊 Akademik Proje Raporu

Projenin teorik arka planı, sistem tasarımı, kural seçim gerekçeleri, test senaryoları, sistemin güçlü/zayıf yönleri ve gelecek geliştirme önerilerini içeren ayrıntılı akademik rapor için:

📘 **[Proje_Raporu.md](Proje_Raporu.md)**

---

## 👤 Geliştirici

- **Geliştirici:** Hüseyin Karakoç
- **Ders:** Bulanık Mantık (Fuzzy Logic)
- **Yıl:** 2026

> 📌 Bu proje, akademik bir dönem ödevi olarak hazırlanmıştır.  
> Kaynak kod ve içerik eğitim amaçlı serbestçe incelenebilir.
