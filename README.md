# Git Folio CLI

Git Folio, GitHub depolarını (repository) analiz ederek istatistiksel metrikleri, topluluk etkileşimlerini ve kod mimarisi yüzdelerini nesnel bir formatta terminale ve Markdown dosyasına raporlayan komut satırı (CLI) aracıdır.

## 1. Spesifikasyonlar
* **Sistem Analizi:** Belirtilen deponun hacim, lisans, son modifikasyon ve sistem etiket verilerini çeker.
* **Etkileşim Metrikleri:** Yıldızlanma, fork, izleyici ve açık işlem (issue) sayılarını listeler.
* **Dil Dağılımı:** Depoda kullanılan programlama dillerinin bayt cinsinden oranlarını yüksek hassasiyetle (%.2f) hesaplar.
* **Otomatik Raporlama:** Elde edilen verileri akademik ve formel bir şablonda `.md` uzantılı bir dökümana aktarır.

## 2. Sistem Kurulumu
Proje PyPI (Python Package Index) üzerinde barındırılmaktadır. Sistem genelinde kullanmak için paket yöneticisi vasıtasıyla kurulabilir:

```bash
pip install git-folio-ahmetsalih
```

## 3. Kullanım Protokolü
Kurulum tamamlandıktan sonra terminal üzerinden hedef GitHub deposunu argüman olarak ileterek analizi başlatabilirsiniz:

```bash
git-folio kullanici_adi/depo_adi
```

**Örnek Uygulama:**
```bash
git-folio fastapi/fastapi
```

## 4. Geliştirici Ortamı (Development)
Sistemi kaynak kodundan derlemek veya üzerinde modifikasyon yapmak için aşağıdaki yönergeleri izleyin:

1. Depoyu yerel ortama klonlayın:
   ```bash
   git clone [https://github.com/ahmetsalih/git-folio-cli.git](https://github.com/ahmetsalih/git-folio-cli.git)
   ```
2. Sanal ortam oluşturup aktif edin:
   ```bash
   python -m venv venv
   ```
3. Sistem bağımlılıklarını kurun:
   ```bash
   pip install -r requirements.txt
   ```
4. Aracı lokal dizinden test edin:
   ```bash
   python src/git_folio/cli.py kullanici_adi/depo_adi
   ```