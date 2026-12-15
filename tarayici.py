# Bu program sadece yerel dosyalarda anahtar BENZERI metinleri arar.
# Bir anahtarin gercek veya aktif oldugunu kontrol etmez.
import json
import os
import re
import sys
from pathlib import Path

PROJE = Path(__file__).resolve().parent

# Bunlar egitim amacli desenlerdir; tum anahtar bicimlerini kapsamaz.
DESENLER = {
    "AWS": r"(?<![A-Za-z0-9_])(?:AKIA|ASIA)[A-Z0-9]{16}(?![A-Za-z0-9_])",
    "Google": r"(?<![A-Za-z0-9_-])AIza[A-Za-z0-9_-]{35}(?![A-Za-z0-9_-])",
    "OpenAI": r"(?<![A-Za-z0-9_-])sk-(?:proj-)?[A-Za-z0-9_-]{20,200}(?![A-Za-z0-9_-])",
}

ATLANAN_KLASORLER = [".git", ".venv", "venv", "node_modules", "__pycache__", "outputs"]
UZANTILAR = [".py", ".txt", ".json", ".yaml", ".yml", ".ini", ".cfg", ".js", ".md"]


def tara(klasor):
    klasor = Path(klasor).resolve()
    if not klasor.is_dir():
        raise ValueError("Taranacak klasor bulunamadi.")

    bulgular = []
    atlananlar = []
    dosya_sayisi = 0

    for konum, alt_klasorler, dosyalar in os.walk(klasor):
        # Gereksiz klasorler ve disariya yonlenen baglantilar taranmaz.
        for ad in alt_klasorler.copy():
            if ad in ATLANAN_KLASORLER or Path(konum, ad).is_symlink():
                alt_klasorler.remove(ad)

        for ad in sorted(dosyalar):
            dosya = Path(konum, ad)
            goreli_ad = dosya.relative_to(klasor).as_posix()
            if dosya.is_symlink():
                continue
            if dosya.suffix.lower() not in UZANTILAR and not ad.startswith(".env"):
                continue

            try:
                if dosya.stat().st_size > 1_000_000:
                    atlananlar.append({"dosya": goreli_ad, "neden": "1 MB siniri"})
                    continue
                metin = dosya.read_text(encoding="utf-8-sig")
            except (OSError, UnicodeError):
                atlananlar.append({"dosya": goreli_ad, "neden": "Okunamadi veya UTF-8 degil"})
                continue

            dosya_sayisi += 1
            satir_no = 0
            for satir in metin.splitlines():
                satir_no += 1
                for tur, desen in DESENLER.items():
                    for eslesme in re.finditer(desen, satir):
                        anahtar = eslesme.group()
                        bulgular.append({
                            "dosya": goreli_ad,
                            "satir": satir_no,
                            "tur": tur,
                            "severity": "YUKSEK",
                            "maskeli_deger": anahtar[:4] + "..." + anahtar[-4:],
                            "oneri": "Gercekse anahtari iptal et ve yenile; kod yerine .env veya Secrets kullan.",
                        })

    bulgular.sort(key=lambda bulgu: (bulgu["dosya"], bulgu["satir"], bulgu["tur"]))
    return {
        "aciklama": "Desen eslesmesi; gerceklik ve gecerlilik kontrol edilmedi.",
        "taranan_dosya": dosya_sayisi,
        "bulgu_sayisi": len(bulgular),
        "bulgular": bulgular,
        "atlananlar": atlananlar,
    }


def kaydet(rapor):
    cikti = PROJE / "outputs"
    cikti.mkdir(exist_ok=True)
    with open(cikti / "rapor.json", "w", encoding="utf-8") as dosya:
        json.dump(rapor, dosya, ensure_ascii=False, indent=4)

    # README ve PDF'deki tabloyla karsilastirmak icin sayilari da kaydet.
    ozet = "# Tarama sonucu\n\n| Tur | Bulgu |\n|---|---:|\n"
    for tur in DESENLER:
        sayi = 0
        for bulgu in rapor["bulgular"]:
            if bulgu["tur"] == tur:
                sayi += 1
        ozet += f"| {tur} | {sayi} |\n"
    ozet += f"\nTaranan dosya: {rapor['taranan_dosya']}\n"
    ozet += f"\nToplam bulgu: {rapor['bulgu_sayisi']}\n"
    ozet += f"\nOkuma/boyut nedeniyle atlanan dosya: {len(rapor['atlananlar'])}\n"
    (cikti / "ozet.md").write_text(ozet, encoding="utf-8")


if __name__ == "__main__":
    # VS Code Run Code ile varsayilan olarak sahte ornekler taranir.
    hedef = PROJE / "ornekler"
    if len(sys.argv) > 1:
        hedef = Path(sys.argv[1])
    try:
        sonuc = tara(hedef)
        kaydet(sonuc)
        print("Taranan dosya:", sonuc["taranan_dosya"])
        print("Bulunan supheli anahtar:", sonuc["bulgu_sayisi"])
        print("Atlanan dosya:", len(sonuc["atlananlar"]))
        print("Rapor: outputs/rapor.json")
    except (ValueError, OSError) as hata:
        print("Islem tamamlanamadi:", hata)
        sys.exit(1)
