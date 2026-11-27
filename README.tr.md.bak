# pdf-slice

[English](README.md) | [Türkçe](README.tr.md)

Büyük boyutlu PDF belgelerinden belirli sayfa aralıklarını hızlıca ayıklayarak yeni PDF dosyaları oluşturan, hafif ve bağımlılığı minimum seviyede tutulan bir komut satırı (CLI) aracıdır.

Özellikle yüzlerce sayfalık teknik dokümanları, kitapları veya raporları **Büyük Dil Modelleri (LLM)** ile çeviri, özetleme veya analiz süreçlerine sokmadan önce bağlam penceresine (context window) uygun küçük parçalara bölmek için tasarlanmıştır.

## Özellikler

- **Esnek Sayfa Seçimi:** Tekil sayfalar (`5`), ardışık aralıklar (`1-10`) veya karma kombinasyonlar (`1-4,15,20-35`) desteklenir.
- **Yüksek Performans:** Yalnızca seçilen sayfa nesnelerini ve ilgili kaynak referanslarını kopyalar; yüzlerce sayfalık dosyalarda milisaniyeler içinde çıktı üretir.
- **Hata ve Sınır Kontrolü:** Geçersiz formatları veya belgenin toplam sayfa sayısını aşan aralıkları işlem öncesinde yakalar.
- **Otomatik Dizin Oluşturma:** Çıktı yolunda belirtilen hedef klasörler mevcut değilse otomatik olarak oluşturulur.

## Gereksinimler

- Python 3.9+
- `pypdf`

## Kurulum

Depoyu yerel ortamınıza klonlayın ve bağımlılığı yükleyin:

```bash
git clone https://github.com/<kullanici-adin>/pdf-slice.git
cd pdf-slice
```

`pypdf` kütüphanesini kurun:

```bash
pip install pypdf
```

*(Ubuntu/Debian sistemlerde paket yöneticisi üzerinden kurmak için: `sudo apt update && sudo apt install -y python3-pypdf`)*

Script'e çalıştırma izni verin:

```bash
chmod +x pdf_slice.py
```

## Kullanım

```bash
./pdf_slice.py -i <kaynak_dosya.pdf> -p <sayfa_araligi> -o <cikti_dosya.pdf>
```

### Parametreler

| Parametre | Kısa | Zorunlu | Açıklama |
| :--- | :---: | :---: | :--- |
| `--input` | `-i` | Evet | Kaynak PDF dosyasının yolu |
| `--pages` | `-p` | Evet | Dışarı aktarılacak sayfalar (Örn: `1-10` veya `1-5,12,20-25`) |
| `--output` | `-o` | Evet | Oluşturulacak yeni PDF dosyasının kaydedileceği yol |

### Örnekler

**1. Belirli bir sayfa aralığını dışarı aktarma (1'den 10'a kadar):**
```bash
./pdf_slice.py -i kitap.pdf -p 1-10 -o parca_01_10.pdf
```

**2. İçindekiler ve ilk bölümü tek dosyada birleştirme:**
```bash
./pdf_slice.py -i kitap.pdf -p 1-4,15-32 -o bolum_01.pdf
```

**3. Çıktıyı yeni bir alt klasöre kaydetme:**
```bash
./pdf_slice.py -i rapor.pdf -p 50-75 -o cikti/bolumler/finansal_analiz.pdf
```

## Hata Yönetimi

Araç, hatalı kullanımda standart hata çıktısına (`stderr`) açıklayıcı mesaj yazdırır ve `1` çıkış koduyla sonlanır:

- **Dosya bulunamadı:** Kaynak yol geçersizse işlem başlatılmaz.
- **Sınır dışı sayfa:** Örneğin 998 sayfalık bir belgede `990-1005` istendiğinde toplam sayfa sayısı bildirilerek işlem durdurulur.
- **Hatalı aralık formatı:** `10-5` (başlangıç bitişten büyük) veya sayısal olmayan ifadeler reddedilir.

## Katkıda Bulunma

Hata bildirimleri ve özellik önerileri için *Issue* açabilir veya doğrudan *Pull Request* gönderebilirsiniz.

## Lisans

Bu proje [MIT Lisansı](LICENSE) altında lisanslanmıştır.