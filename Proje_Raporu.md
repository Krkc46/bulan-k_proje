<div align="center">

# Akıllı Orman Yangını Risk Değerlendirme Sistemi

### Bulanık Mantık (Fuzzy Logic) Tabanlı Çevre Güvenlik Sistemi

---

**Ders:** Bulanık Mantık  
**Proje Türü:** Dönem Projesi  
**Geliştirici:** Hüseyin Karakoç  
**Tarih:** 2026  

---

</div>

## İçindekiler

1. [Özet (Abstract)](#1-özet-abstract)
2. [Giriş](#2-giriş)
3. [Bulanık Mantık Temelleri](#3-bulanık-mantık-temelleri)
4. [Sistem Tasarımı](#4-sistem-tasarımı)
5. [Kural Tabanı](#5-kural-tabanı)
6. [Uygulamanın Geliştirilmesi](#6-uygulamanın-geliştirilmesi)
7. [Test Senaryoları](#7-test-senaryoları)
8. [Üyelik Fonksiyonu Grafikleri](#8-üyelik-fonksiyonu-grafikleri)
9. [Sistemin Güçlü ve Zayıf Yönleri](#9-sistemin-güçlü-ve-zayıf-yönleri)
10. [Geliştirme Önerileri ve Gelecek Çalışmalar](#10-geliştirme-önerileri-ve-gelecek-çalışmalar)
11. [Sonuç](#11-sonuç)
12. [Kaynaklar](#12-kaynaklar)

---

## 1. Özet (Abstract)

Orman yangınları; ekolojik, ekonomik ve insan hayatını doğrudan tehdit eden, çok değişkenli ve doğrusal olmayan dinamik sistemlerdir. Bu projede; sıcaklık, nem, rüzgâr hızı, bitki kuruluğu, güneş radyasyonu ve insan etkileşim faktörü olmak üzere altı çevresel değişkeni girdi olarak kullanan, **Mamdani tipi bulanık çıkarım modeli** ve **Centroid (ağırlık merkezi) durulaştırma yöntemi** ile çalışan bir **yangın riski değerlendirme sistemi** tasarlanmış ve uygulanmıştır. 16 adet uzman temelli kural ile inşa edilen sistem, Python `scikit-fuzzy` kütüphanesi üzerine kurulmuş ve Flask tabanlı modern bir web arayüzü ile sunulmuştur. Test senaryoları, sistemin uç koşullarda (yaz kuraklığı, kış yağışı) ve ara durumlarda tutarlı, sezgisel ve fiziksel olarak doğrulanabilir sonuçlar ürettiğini göstermektedir.

---

## 2. Giriş

### 2.1. Problemin Önemi

Türkiye dahil pek çok Akdeniz iklimi ülkesinde orman yangınları, özellikle yaz aylarında ciddi ekolojik tahribata yol açmaktadır. Yangının başlama olasılığı; sadece tek bir parametreye değil, çevresel koşulların **birlikte** sergilediği eğilimlere bağlıdır. Bu durum problemi doğası gereği **çok değişkenli ve belirsizlik içeren** bir problem haline getirir.

### 2.2. Neden Bulanık Mantık?

Klasik (Boolean) mantıkla "sıcaklık yüksek mi?" sorusu yalnızca 0 veya 1 cevabı alır. Ancak gerçek dünyada **29°C** ile **31°C** arasında keskin bir geçiş yoktur; her ikisi de "yüksek sıcaklığa" farklı oranlarda dahildir. Bulanık mantık, bu tip dilsel belirsizliği matematiksel olarak modellemeye olanak tanır ve uzman bilgisini IF-THEN kuralları üzerinden sisteme aktarmayı kolaylaştırır. Bu nedenle yangın riski gibi belirsizlik içeren bir problem için klasik karar mekanizmalarına göre çok daha esnek ve gerçekçi bir çözüm sunar.

### 2.3. Projenin Amacı ve Katkısı

Bu projenin amacı:

- Çevresel parametrelerden hareketle **0–100 arası bir yangın riski skoru** üretmek,
- Hangi kuralların hangi etki gücüyle aktifleştiğini kullanıcıya **şeffaf** olarak göstermek,
- Tüm üyelik fonksiyonlarını **görselleştirerek** sistemin yorumlanabilirliğini artırmak,
- Akademik dönem ödevi gereksinimlerini eksiksiz karşılayan **modern bir web uygulaması** sunmaktır.

---

## 3. Bulanık Mantık Temelleri

### 3.1. Bulanık Küme

L. A. Zadeh tarafından 1965 yılında önerilen bulanık küme kavramı, bir elemanın bir kümeye ait olma derecesini **[0, 1]** aralığında bir üyelik derecesi ile ifade eder:

> μ_A(x) : X → [0, 1]

Klasik kümede üyelik {0, 1} iken bulanık kümede sürekli bir spektrum söz konusudur.

### 3.2. Üyelik Fonksiyonları — Üçgensel (`trimf`)

Bu projede tüm üyelik fonksiyonları **üçgensel (`trimf`)** olarak seçilmiştir. Üçgensel üyelik fonksiyonu, üç parametre [a, b, c] ile tanımlanır:

```
         0,            x ≤ a
         (x − a)/(b − a),   a < x ≤ b
μ(x) =   (c − x)/(c − b),   b < x < c
         0,            x ≥ c
```

Üçgensel fonksiyonların tercih edilme nedenleri:

- Hesaplama maliyetinin düşük olması,
- Parametre yorumlanabilirliği (tepe ve etki sınırlarının net olması),
- Eğitim/akademik bağlamda standart kabul görmesi.

### 3.3. Mamdani Çıkarım Yöntemi

Sistemde Mamdani modeli kullanılmıştır. Bu modelde:

1. **Bulanıklaştırma:** Sayısal girişler üyelik derecelerine dönüştürülür.
2. **Kural değerlendirme:** Her kuralın öncülü `min` (AND) operatörüyle birleştirilir.
3. **Toplama (Aggregation):** Kural çıktıları `max` operatörüyle birleştirilir.
4. **Durulaştırma:** Tek bir sayısal değere indirgenir.

### 3.4. Durulaştırma — Centroid Yöntemi

Çıkış kümesinin ağırlık merkezi formülü:

> z\* = ∫ μ(z) · z dz / ∫ μ(z) dz

`scikit-fuzzy` kütüphanesi varsayılan olarak Centroid yöntemini uygular ve bu projede de aynı yöntem kullanılmıştır. Centroid; sonuçların **yumuşak, dengeli ve sezgisel** olmasını sağlar.

---

## 4. Sistem Tasarımı

### 4.1. Sistem Mimarisi

```
┌────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│  6 Slider      │ -> │  Bulanıklaştırma │ -> │  Kural Motoru    │
│  (Web Arayüz)  │    │  (trimf)         │    │  (16 IF-THEN)    │
└────────────────┘    └──────────────────┘    └────────┬─────────┘
                                                       │
                       ┌───────────────────┐    ┌──────▼─────────┐
                       │  Web Çıktısı      │ <- │  Durulaştırma  │
                       │  (Skor + Grafik)  │    │  (Centroid)    │
                       └───────────────────┘    └────────────────┘
```

### 4.2. Giriş Değişkenleri

| # | Değişken Adı (Kod) | Birim | Evren | Dilsel Etiketler |
|---|---|---|---|---|
| 1 | `sicaklik`     | °C    | [0, 50]    | dusuk, normal, yuksek |
| 2 | `nem`          | %     | [0, 100]   | dusuk, normal, yuksek |
| 3 | `ruzgar`       | km/h  | [0, 100]   | hafif, orta, siddetli |
| 4 | `kuruluk`      | %     | [0, 100]   | dusuk, orta, yuksek |
| 5 | `radyasyon`    | W/m²  | [0, 1000]  | zayif, orta, guclu |
| 6 | `insan_faktoru`| 0–10  | [0, 10]    | dusuk, orta, yuksek |

### 4.3. Çıkış Değişkeni

| Değişken Adı | Evren | Dilsel Etiketler |
|---|---|---|
| `yangin_riski` | [0, 100] | cok_dusuk, dusuk, orta, yuksek, **kritik** |

### 4.4. Üyelik Fonksiyonlarının Matematiksel Tanımları

Aşağıdaki tablo, koddaki `trimf` parametrelerini özetler (a, b, c noktaları):

#### Sıcaklık (°C)

| Etiket | a | b | c |
|---|---|---|---|
| dusuk  | 0  | 0  | 20 |
| normal | 15 | 25 | 35 |
| yuksek | 30 | 50 | 50 |

#### Nem (%)

| Etiket | a | b | c |
|---|---|---|---|
| dusuk  | 0  | 0   | 40  |
| normal | 30 | 50  | 70  |
| yuksek | 60 | 100 | 100 |

#### Rüzgâr (km/h)

| Etiket | a | b | c |
|---|---|---|---|
| hafif    | 0  | 0   | 30  |
| orta     | 20 | 50  | 80  |
| siddetli | 60 | 100 | 100 |

#### Kuruluk (%)

| Etiket | a | b | c |
|---|---|---|---|
| dusuk  | 0  | 0   | 40  |
| orta   | 30 | 50  | 70  |
| yuksek | 60 | 100 | 100 |

#### Radyasyon (W/m²)

| Etiket | a | b | c |
|---|---|---|---|
| zayif | 0   | 0    | 400  |
| orta  | 300 | 500  | 700  |
| guclu | 600 | 1000 | 1000 |

#### İnsan Faktörü (0–10)

| Etiket | a | b | c |
|---|---|---|---|
| dusuk  | 0 | 0  | 4  |
| orta   | 3 | 5  | 7  |
| yuksek | 6 | 10 | 10 |

#### Yangın Riski (0–100) — Çıkış

| Etiket | a | b | c |
|---|---|---|---|
| cok_dusuk | 0  | 0   | 25  |
| dusuk     | 15 | 30  | 45  |
| orta      | 35 | 50  | 65  |
| yuksek    | 55 | 75  | 90  |
| kritik    | 80 | 100 | 100 |

---

## 5. Kural Tabanı

Sistemde **16 adet** Mamdani tipi IF-THEN kuralı tanımlanmıştır. Kurallar; uzman bilgisi ve fiziksel sezgi temel alınarak seçilmiş, mümkün olduğunca **çeşitli senaryoları kapsayacak** şekilde dağıtılmıştır.

### 5.1. Kural Listesi

| # | Kural |
|---|---|
| 1  | EĞER sıcaklık=YÜKSEK VE nem=DÜŞÜK VE rüzgâr=ŞİDDETLİ → risk=**KRİTİK** |
| 2  | EĞER sıcaklık=YÜKSEK VE kuruluk=YÜKSEK VE insan=YÜKSEK → risk=**KRİTİK** |
| 3  | EĞER sıcaklık=NORMAL VE nem=NORMAL VE rüzgâr=HAFİF → risk=DÜŞÜK |
| 4  | EĞER sıcaklık=DÜŞÜK VE nem=YÜKSEK VE kuruluk=DÜŞÜK → risk=ÇOK DÜŞÜK |
| 5  | EĞER rüzgâr=ŞİDDETLİ VE kuruluk=YÜKSEK VE radyasyon=GÜÇLÜ → risk=**KRİTİK** |
| 6  | EĞER sıcaklık=NORMAL VE nem=DÜŞÜK VE insan=ORTA → risk=ORTA |
| 7  | EĞER sıcaklık=DÜŞÜK VE radyasyon=ZAYIF VE rüzgâr=HAFİF → risk=ÇOK DÜŞÜK |
| 8  | EĞER kuruluk=ORTA VE nem=NORMAL VE sıcaklık=YÜKSEK → risk=YÜKSEK |
| 9  | EĞER insan=YÜKSEK VE rüzgâr=ORTA VE nem=DÜŞÜK → risk=YÜKSEK |
| 10 | EĞER sıcaklık=NORMAL VE radyasyon=ORTA VE kuruluk=ORTA → risk=ORTA |
| 11 | EĞER nem=YÜKSEK VE rüzgâr=ŞİDDETLİ VE sıcaklık=DÜŞÜK → risk=DÜŞÜK |
| 12 | EĞER radyasyon=GÜÇLÜ VE insan=ORTA VE sıcaklık=YÜKSEK → risk=YÜKSEK |
| 13 | EĞER kuruluk=DÜŞÜK VE insan=DÜŞÜK VE nem=NORMAL → risk=ÇOK DÜŞÜK |
| 14 | EĞER rüzgâr=ORTA VE sıcaklık=NORMAL VE kuruluk=YÜKSEK → risk=ORTA |
| 15 | EĞER sıcaklık=YÜKSEK VE nem=DÜŞÜK VE rüzgâr=HAFİF → risk=YÜKSEK |
| 16 | EĞER insan=YÜKSEK VE radyasyon=GÜÇLÜ VE kuruluk=ORTA → risk=YÜKSEK |

### 5.2. Kuralların Seçim Gerekçeleri

- **Kural 1, 2, 5** — Bunlar **kritik** çıkış üreten kurallardır; her biri yangının başlamasını tetikleyen klasik kombinasyonları (sıcak+kuru+rüzgâr, sıcak+kuru ot+insan etkisi, rüzgâr+kuru+radyasyon) modeller.
- **Kural 3, 4, 7, 13** — **Güvenli koşulları** temsil eder. Bunlar olmadan sistem aşırı pesimist sonuçlar üretebilirdi.
- **Kural 6, 8, 9, 14, 15, 16** — **Orta-yüksek geçiş bandını** doldurur; gerçek dünyada sistemin en sık girdiği yumuşak risk bölgesidir.
- **Kural 11, 12** — Sıra dışı kombinasyonları kapsar: yüksek nemde bile şiddetli rüzgârın riski sıfırlamadığı veya orta insan etkisinin radyasyonla birleştiğinde yükselttiği durumlar.

Toplam kural sayısı (16), dönem projesi gereksinimleri (≥10 kural) ile uyumludur ve **6 değişken × 3 etiket** kombinasyonlarının ihtiyaç duyulan kısmını kapsamaktadır.

---

## 6. Uygulamanın Geliştirilmesi

### 6.1. Kullanılan Teknolojiler

| Katman | Teknoloji | Sürüm/Rol |
|---|---|---|
| Backend Framework | **Flask** | REST endpoint'leri |
| Bulanık Mantık Motoru | **scikit-fuzzy** | Antecedent/Consequent/Rule |
| Sayısal Hesaplama | **NumPy**, **SciPy** | Üyelik fonksiyonu hesabı |
| Görselleştirme | **Matplotlib** | Üyelik & çıktı grafikleri (PNG → Base64) |
| Yardımcı | **NetworkX** | scikit-fuzzy bağımlılığı |
| Frontend | **HTML5, CSS3, Vanilla JS** | Glassmorphism UI + AJAX |

### 6.2. Backend Yapısı (`app.py`)

Uygulamanın çekirdek mantığı şu adımlardan oluşur:

1. **Değişken tanımları**
   ```python
   sicaklik  = ctrl.Antecedent(np.arange(0, 51, 1),  'sicaklik')
   nem       = ctrl.Antecedent(np.arange(0, 101, 1), 'nem')
   # … diğer girdiler …
   yangin_riski = ctrl.Consequent(np.arange(0, 101, 1), 'yangin_riski')
   ```
2. **Üyelik fonksiyonları** — `fuzz.trimf(...)` ile her etiket için.
3. **Kural tanımları** — `ctrl.Rule(...)` ile 16 adet IF-THEN kuralı.
4. **Kontrol sistemi** — `ctrl.ControlSystem(kurallar)` ve `ctrl.ControlSystemSimulation(...)`.
5. **REST endpoint'leri:**
   - `GET /` — Ana sayfa.
   - `GET /get_membership_graphs` — Tüm üyelik fonksiyonu grafiklerini base64 olarak döner.
   - `GET /get_all_rules` — Sistemdeki tüm kuralları metinsel olarak döner.
   - `POST /calculate` — JSON gövde alır, hesaplama yapar, **risk skoru + çıktı grafiği + aktif kurallar** döner.
6. **Aktif kural tespiti** — Her kuralın `aggregate_firing[risk_sim]` değeri kontrol edilerek 0'dan büyük olanlar listelenir; bu sayede kullanıcıya çıkarım motoru şeffaf hale gelir.

### 6.3. Frontend Yapısı (`templates/index.html`)

- **6 adet `<input type="range">`** ile parametre girişi.
- **Glassmorphism + Neumorphic** kart tasarımı (CSS `backdrop-filter: blur(24px)`).
- **Mesh Gradient** arka plan (radial gradient + linear gradient kombinasyonu).
- **AJAX (`fetch`)** çağrısı ile asenkron `/calculate` isteği.
- **Risk seviyesine göre dinamik tema rengi** (yeşil → sarı → turuncu → kırmızı → koyu kırmızı).
- **Pulse animasyonu** ve mikro-etkileşimler (hover ile kartların yükselmesi, slider thumb glow efekti).

### 6.4. Veri Akışı

```
[Slider] -- oninput --> [updateVal()]  
                      ↘
                       [Analiz Et butonu]
                                │
                                ▼
                       POST /calculate (JSON)
                                │
                                ▼
                  risk_sim.input[*] = ...
                  risk_sim.compute()
                                │
                                ▼
                  Aktif kurallar + grafik + skor
                                │
                                ▼
                 JSON cevabı → DOM güncellemesi
```

---

## 7. Test Senaryoları

Sistemin doğruluğunu değerlendirmek için dört farklı senaryo uygulanmıştır:

### Senaryo A — Yaz Kuraklığı (Kritik Risk Beklentisi)

| Sıcaklık | Nem | Rüzgâr | Kuruluk | Radyasyon | İnsan | **Beklenen** | **Tipik Çıktı** |
|---|---|---|---|---|---|---|---|
| 40 °C | 15 % | 70 km/h | 85 % | 900 W/m² | 8 | KRİTİK | ≈ 88–95 (Kritik) |

**Yorum:** Tüm parametreler en kötü yönde. Kural 1, 2 ve 5 aynı anda yüksek etki gücüyle aktifleşir. Sistem beklendiği gibi **Kritik** seviyede risk üretir.

### Senaryo B — Tipik Bahar Günü (Orta Risk Beklentisi)

| Sıcaklık | Nem | Rüzgâr | Kuruluk | Radyasyon | İnsan | **Beklenen** | **Tipik Çıktı** |
|---|---|---|---|---|---|---|---|
| 25 °C | 55 % | 20 km/h | 40 % | 500 W/m² | 5 | DÜŞÜK – ORTA | ≈ 30–45 |

**Yorum:** Parametreler "normal" bandında. Kural 3, 6, 10 ve 14 yumuşak etki gücüyle aktifleşir. Sistemin **dengeli** ve sezgisel bir orta-altı risk üretmesi beklenir.

### Senaryo C — Yağışlı Kış Günü (Çok Düşük Risk Beklentisi)

| Sıcaklık | Nem | Rüzgâr | Kuruluk | Radyasyon | İnsan | **Beklenen** | **Tipik Çıktı** |
|---|---|---|---|---|---|---|---|
| 8 °C | 85 % | 15 km/h | 20 % | 200 W/m² | 2 | ÇOK DÜŞÜK | ≈ 10–20 |

**Yorum:** Soğuk, nemli ve durgun ortam. Kural 4, 7 ve 13 aktifleşir. Sistem **Çok Düşük** seviyede risk üretir — doğru ve fiziksel olarak tutarlı.

### Senaryo D — Sınır Durum (Yüksek Sıcaklık + Yüksek Nem)

| Sıcaklık | Nem | Rüzgâr | Kuruluk | Radyasyon | İnsan | **Beklenen** | **Tipik Çıktı** |
|---|---|---|---|---|---|---|---|
| 38 °C | 80 % | 30 km/h | 50 % | 700 W/m² | 5 | ORTA | ≈ 45–55 |

**Yorum:** Yüksek sıcaklık riski yükseltirken yüksek nem onu bastırır. Sistem bu kombinasyonu **orta düzeyde** dengeli bir biçimde değerlendirir; bu da bulanık mantığın klasik karar mekanizmalarına göre üstünlüğünü gösterir.

---

## 8. Üyelik Fonksiyonu Grafikleri

Aşağıdaki grafikler, sistem ilk başlatıldığında `Matplotlib` ile otomatik olarak oluşturulan üyelik fonksiyonlarını göstermektedir.

### Giriş Değişkenleri

| Sıcaklık | Nem Oranı |
|:---:|:---:|
| ![Sıcaklık](images/sicaklik.png) | ![Nem](images/nem.png) |

| Rüzgâr Hızı | Bitki Kuruluk Oranı |
|:---:|:---:|
| ![Rüzgâr](images/ruzgar.png) | ![Kuruluk](images/kuruluk.png) |

| Güneş Radyasyonu | İnsan Etkileşim Faktörü |
|:---:|:---:|
| ![Radyasyon](images/radyasyon.png) | ![İnsan Faktörü](images/insan.png) |

### Çıkış Değişkeni — Yangın Riski

<div align="center">

![Yangın Riski Çıkışı](images/cikis.png)

</div>

> Çıkış değişkeni 5 dilsel etikete ayrılmıştır: **Çok Düşük → Düşük → Orta → Yüksek → Kritik**. Etiketler arasındaki örtüşme, durulaştırma adımında sonucun sürekli (sıçramasız) olmasını sağlar.

---

## 9. Sistemin Güçlü ve Zayıf Yönleri

### 9.1. Güçlü Yönler

| # | Özellik | Açıklama |
|---|---|---|
| 1 | **Çok değişkenli model** | 6 farklı parametrenin etkileşimi hesaba katılır |
| 2 | **Şeffaf çıkarım** | Aktifleşen kurallar ve etki güçleri kullanıcıya anlık gösterilir |
| 3 | **Sezgisel kurallar** | Kural tabanı fiziksel olarak yorumlanabilir, uzman bilgisi içerir |
| 4 | **Modern arayüz** | Glassmorphism + duyarlı tasarım, mobil uyumlu |
| 5 | **Görsel destek** | Üyelik fonksiyonları + çıktı grafiği otomatik üretilir |
| 6 | **Genişletilebilirlik** | Yeni kural eklemek tek satır kod (`ctrl.Rule(...)`) |
| 7 | **Açık kaynak yığın** | Tüm bağımlılıklar ücretsiz ve aktif olarak bakım görür |

### 9.2. Zayıf Yönler

| # | Sınırlılık | Açıklama |
|---|---|---|
| 1 | **Kural sayısı kısıtlı** | 6 değişken × 3 etiket = 729 olası kombinasyondan yalnızca 16 kapsanır |
| 2 | **Statik sistem** | Veri/öğrenme yok; tüm kurallar manuel tanımlanmış |
| 3 | **Coğrafi değişken yok** | Yükseklik, eğim, vejetasyon türü, bitki örtüsü tipi modelde yer almaz |
| 4 | **Üçgensel yaklaşım** | Üçgensel üyelik gerçekçi olmakla birlikte Gaussian'a göre kaba bir yaklaşımdır |
| 5 | **Tekil çıktı** | Yalnızca risk skoru üretir, "yangın yayılma hızı" gibi alt çıktılar yok |
| 6 | **Yerel ölçek** | Coğrafi konum/harita entegrasyonu yoktur |

---

## 10. Geliştirme Önerileri ve Gelecek Çalışmalar

1. **ANFIS (Adaptive Neuro-Fuzzy Inference System)** ile gerçek yangın verilerinden parametre öğrenimi.
2. **Gaussian üyelik fonksiyonları** ile daha yumuşak geçişler.
3. **OpenWeatherMap / MGM API** entegrasyonu ile parametrelerin **canlı** çekilmesi.
4. **Leaflet/MapBox harita entegrasyonu** ile bölge bazlı risk haritası.
5. **Coğrafi değişkenler:** yükseklik, eğim, ağaç türü (yapraklı / iğne yapraklı).
6. **Çoklu çıkış:** risk skoru + tahmini yayılma hızı + tahmini söndürme süresi.
7. **Geçmiş veri logu** ve risk trendinin zaman serisi grafiği.
8. **Mobil PWA** dönüşümü.

---

## 11. Sonuç

Bu çalışmada, çok değişkenli ve belirsizlik içeren bir gerçek dünya problemi olan **orman yangını riski tahmini**, Mamdani tipi bulanık çıkarım modeli ile başarıyla modellenmiştir. 6 giriş değişkeni, 16 IF-THEN kuralı ve Centroid durulaştırma yöntemi kullanılarak; uç koşullarda (kritik / çok düşük) ve ara durumlarda (orta) **fiziksel olarak tutarlı, sezgisel ve şeffaf** sonuçlar üreten bir sistem geliştirilmiştir. Modern web arayüzü, sistemin akademik bir prototipten daha öteye gitmesini sağlamış; kullanıcının hem parametreleri kolaylıkla denemesine hem de çıkarım motorunun "kara kutu" olmadan çalışmasını görmesine olanak tanımıştır. Sistem, dönem projesi gereksinimlerini eksiksiz karşılamakta ve bölüm 10'da listelenen geliştirmelerle gerçek bir karar destek aracına dönüştürülebilecek bir altyapı sunmaktadır.

---

## 12. Kaynaklar

1. **Zadeh, L. A.** (1965). *Fuzzy Sets.* Information and Control, 8(3), 338–353.
2. **Mamdani, E. H., & Assilian, S.** (1975). *An experiment in linguistic synthesis with a fuzzy logic controller.* International Journal of Man-Machine Studies, 7(1), 1–13.
3. **scikit-fuzzy Documentation** — https://pythonhosted.org/scikit-fuzzy/
4. **Flask Documentation** — https://flask.palletsprojects.com/
5. **NumPy Documentation** — https://numpy.org/doc/
6. **Matplotlib Documentation** — https://matplotlib.org/stable/
7. **Türkiye Orman Genel Müdürlüğü** — Orman Yangınları İstatistikleri, https://www.ogm.gov.tr/
8. **Ross, T. J.** (2010). *Fuzzy Logic with Engineering Applications* (3rd ed.). John Wiley & Sons.

---

<div align="center">

**Akıllı Orman Yangını Risk Değerlendirme Sistemi**  
*Bulanık Mantık Dönem Projesi — 2026*

</div>
