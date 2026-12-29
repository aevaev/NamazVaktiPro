# 🕌 Namaz Vakti Pro (Beta)

Diyanet verileriyle namaz vakitlerini gösteren, vakit yaklaşınca tam ekran hatırlatma yapan bir Windows masaüstü uygulaması. - Python, CustomTkinter

<p align="center">
  <img width="382" alt="Namaz Vakti Pro ana ekranı" src="https://github.com/user-attachments/assets/b289f4eb-094d-4a9d-a861-83578e7211e6" />
</p>

<img width="1914" height="1073" alt="image" src="https://github.com/user-attachments/assets/15a47f26-a842-4c18-87eb-d10ae79c7a45" />


## ✨ Özellikler

- **Günlük vakitler:** İmsak, Sabah (güneş), Öğle, İkindi, Akşam ve Yatsı
- **Canlı takip:** Mevcut vakit, kalan süre, tarih ve saat
- **İl ve ilçe seçimi:** Türkiye'nin 81 ili ve ilçeleri
- **Tam ekran hatırlatma:** Vaktin bitmesine 2 saat, 1 saat, 30 dakika ve 15 dakika kala, ayrıca yeni vakit girdiğinde
- **Kıldım / Ertele:** "Namazı Kıl / Kıldım" seçilince sonraki vakit girene kadar ara hatırlatma gelmez
- **Ayet / hadis:** Hatırlatmadaki düğmelerden sonra Diyanet Haber'den alınan bir metin gösterilir
- **Sistem tepsisi:** Pencere kapatıldığında uygulama arka planda çalışmaya devam eder

## İndir

[Yükle](https://github.com/aevaev/NamazVaktiPro/releases/download/uygulama/Namaz.Vakti.Pro.exe)

## 🛠️ Çalıştırma

```bash
git clone https://github.com/aevaev/NamazVaktiPro.git
cd NamazVaktiPro
pip install -r requirements.txt
python main.py
```

> Komutu proje kök dizininde çalıştırın; renk dosyası göreli yolla okunur.

## ⚙️ Kullanım

1. Gizli simgeleri gösterden Namaz Vakti Pro simgesine sağ tıklayıp **Ayarlar**'ı açın.
2. İl ve ilçenizi seçip **Kaydet**'e basın.
3. Yeni konumun vakitleri için gizli simge menüsünden **Aç**'ı seçin.

Uygulamayı tamamen kapatmak için tepsi menüsündeki **Kapat**'ı kullanın.

Ayarlar, sistemin geçici klasöründeki (%temp%) `namazVaktiPro.json` dosyasında tutulur.

## 📁 Proje Yapısı

```
NamazVaktiPro/
├── main.py              # Main
└── src/
    ├── app.py           # sistem
    ├── api/             # api
    ├── core/            # ayarlar
    ├── views/           # gui
    ├── utils/           # zaman,renk
    └── assest/          # medya
```

## ⚠️ Not

Uygulama beta aşamasındadır. Vakitler Diyanet'in web sayfasından okunduğu için sitedeki bir değişiklik uygulamayı etkileyebilir.

![Görüntülenme](https://api.visitorbadge.io/api/visitors?path=https%3A%2F%2Fgithub.com%2Faevaev%2FNamazVaktiPro&label=G%C3%B6r%C3%BCnt%C3%BClenme&countColor=%23263759)
