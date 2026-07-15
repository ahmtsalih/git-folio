import time
from datetime import datetime
import typer
import requests
from rich.console import Console
from rich.progress import Progress
from rich.table import Table
from rich.panel import Panel

app = typer.Typer(help="GitHub depoları için istatistiksel analiz ve raporlama aracı.")
console = Console()

@app.command()
def analyze(
    repo: str = typer.Argument(..., help="Hedef depo (format: kullanici/depo)"),
    export: str = typer.Option("markdown", "--export", "-e", help="Çıktı formatı (markdown/md)")
):
    console.print(f"\n[bold]Sistem analizi başlatıldı:[/bold] {repo}\n")
    
    with Progress() as progress:
        task = progress.add_task("[white]Veri çekimi ve metrik analizi yapılıyor...", total=100)
        
        # 1. İstek: Ana depo verileri
        url = f"https://api.github.com/repos/{repo}"
        response = requests.get(url)
        progress.update(task, advance=40) 
        
        if response.status_code != 200:
            console.print(f"[bold red]HATA:[/bold red] Hedef depo ile bağlantı kurulamadı. HTTP Durum Kodu: {response.status_code}")
            raise typer.Exit(code=1) 
        
        data = response.json()
        
        # 2. İstek: Dil bağımlılıkları
        lang_url = data.get("languages_url")
        lang_response = requests.get(lang_url)
        languages = lang_response.json() if lang_response.status_code == 200 else {}
        progress.update(task, advance=40)
        
        time.sleep(0.3) 
        progress.update(task, advance=20) 
            
    console.print("\n[bold]Veri işleme tamamlandı.[/bold]")
    
    # Veri Dönüşümleri (Parsing)
    topics = ", ".join(data.get('topics', [])) if data.get('topics') else "Tanımsız"
    size_mb = round(data.get('size', 0) / 1024, 2)
    
    try:
        updated_at = datetime.strptime(data.get('updated_at'), "%Y-%m-%dT%H:%M:%SZ").strftime("%d.%m.%Y %H:%M")
    except:
        updated_at = "Geçersiz Format"
    
    # Terminal Çıktısı (Nesnel ve Formel)
    table = Table(title=f"İstatistiksel Depo Analizi: {data.get('name')}", show_lines=True)
    table.add_column("Metrik", style="white", no_wrap=True)
    table.add_column("Değer", style="white")
    
    table.add_row("Açıklama", str(data.get('description')))
    table.add_row("Sistem Etiketleri", topics)
    table.add_row("Yıldız / İzleyici Oranı", f"{data.get('stargazers_count')} / {data.get('subscribers_count')}")
    table.add_row("Fork / Açık Issue Sayısı", f"{data.get('forks_count')} / {data.get('open_issues_count')}")
    table.add_row("Toplam Hacim", f"{size_mb} MB")
    table.add_row("Son Modifikasyon", updated_at)
    
    lisans_bilgisi = data.get('license')['name'] if data.get('license') else "Tanımsız"
    table.add_row("Lisans Protokolü", lisans_bilgisi)
    
    console.print(table)

    # Dil Dağılımı Analizi
    if languages:
        total_bytes = sum(languages.values())
        lang_str = ""
        for lang, bytes_count in languages.items():
            percent = (bytes_count / total_bytes) * 100
            lang_str += f"{lang}: %{percent:.2f}   "
        
        console.print(Panel(lang_str, title="Dil Dağılımı ve Kod Mimarisi", border_style="white"))

    # Akademik/Formel Markdown Raporu
    if export.lower() in ["markdown", "md"]:
        dosya_adi = f"{data.get('name')}_analiz_raporu.md"
        
        md_langs = "\n".join([f"* **{lang}:** %{(bytes_count/total_bytes)*100:.2f}" for lang, bytes_count in languages.items()]) if languages else "*Sistem dili verisine ulaşılamadı.*"
        
        markdown_icerik = f"""# Depo Analiz Raporu: {data.get('name')}

> **Proje Tanımı:** {data.get('description')}

## 1. Etkileşim ve Topluluk Metrikleri
* **Yıldızlanma Sayısı:** {data.get('stargazers_count')}
* **İzleyici Sayısı:** {data.get('subscribers_count')}
* **Fork Sayısı:** {data.get('forks_count')}
* **Açık İşlem (Issue) Sayısı:** {data.get('open_issues_count')}

## 2. Teknik Spesifikasyonlar
* **Toplam Hacim:** {size_mb} MB
* **Son Modifikasyon Tarihi:** {updated_at}
* **Lisans Protokolü:** {lisans_bilgisi}
* **Sistem Etiketleri:** {topics}
* **Depo URL:** {data.get('html_url')}

## 3. Dil Dağılımı Yüzdeleri
{md_langs}

---
*İşbu belge, git-folio CLI otomasyon aracı vasıtasıyla {time.strftime("%d.%m.%Y")} tarihinde sistemden otomatik olarak derlenmiştir.*
"""
        with open(dosya_adi, "w", encoding="utf-8") as f:
            f.write(markdown_icerik)
            
        console.print(f"\n[bold]Raporlama tamamlandı. Dosya dizine kaydedildi:[/bold] {dosya_adi}\n")

if __name__ == "__main__":
    app()