# Gizli Bilgi Yonetimi ve Sizinti Tarayicisi

Baslangic seviyesinde Python donem projesi. Bir klasordeki metin dosyalarinda AWS, Google ve OpenAI anahtarina benzeyen metinler aranir. Gercek anahtar kullanilmaz, API cagrisi yapilmaz ve bulgularin gecerli oldugu iddia edilmez.

## Problem ve veri kaynagi

API anahtarlarini kaynak koduna yazmak, kod paylasildiginda sizintiya yol acabilir. Bu program anahtar benzeri metinleri bulup dosya, satir, onem derecesi ve oneriyi JSON raporuna yazar. Tam anahtar yerine maskeli deger kullanilir.

Veri kaynagi bu depodaki [ornekler/](ornekler/) klasorudur; sahte degerler sifirlardan uretilmistir. Hicbir saglayicidan anahtar alinmamistir. [aws.txt](ornekler/alt_klasor/aws.txt), [google.txt](ornekler/alt_klasor/google.txt) ve [openai.txt](ornekler/alt_klasor/openai.txt) iki sahte ornek icerir. Her dosyanin ilk satiri desene uyar, ikinci satiri uymaz.

## Hizli baslangic - VS Code

1. Proje klasorunu VS Code ile ac.
2. `tarayici.py` dosyasini acip **Run Python File** veya Code Runner ile calistir. Tarayicinin harici paket ihtiyaci yoktur; Python 3.10 veya ustu kullan.
3. `outputs/rapor.json` ve `outputs/ozet.md` dosyalarini incele.

Terminalden ayni islem:

```powershell
python tarayici.py
```

Baska bir **sahte test klasorunu** taramak icin:

```powershell
python tarayici.py "C:\ornek\sahte_test_klasoru"
```

Arguman verilmezse, terminalin konumundan bagimsiz olarak kodun yanindaki `ornekler` taranir. Tarama raporu her calistirmada yenilenir. Teslimden once varsayilan orneklerle yeniden calistir; README/PDF'deki sayilar bu orneklere aittir. Gecersiz klasorde program hata verir ve onceki rapor korunur; eski raporu yeni sonuc sanma.

## Beklenen ve yerelde dogrulanan sonuc

| Tur | Bulgu |
|---|---:|
| AWS | 1 |
| Google | 1 |
| OpenAI | 1 |
| Toplam | 3 |

3 dosya taranir. Bu tabloda **benzersiz anahtar sayisi degil, metindeki eslesme sayisi** kullanilir. Ayni deger iki satirda varsa iki bulgu olur. YUKSEK, gercek bir anahtar olmasi durumundaki onceligi anlatir; sahte veriler icin gercek risk tespiti degildir.

## Gizli bilgileri koddan ayirma deneyi

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python env_ornegi.py
```

`.env` yalnizca `SADECE_SAHTE_DEMO_DEGERI` icerir. `python-dotenv` bu dosyayi okur, `os.getenv` degeri alir. Program degeri ekrana yazmaz. Kutuphane varsayilan olarak zaten tanimli ortam degiskeninin uzerine yazmaz.

`.env` dosyasi sifreli degildir. `.gitignore`, Git tarafindan henuz izlenmeyen bu dosyanin eklenmesini onler; gecmiste commit edilmis bir sirri kaldirmaz. Depoda yalnizca sahte `.env.example` bulunur. `.env` dosyasini ZIP veya LMS'ye ekleme.

Git deposunu olusturduktan sonra su komut `.env` icin eslesen kurali gostermelidir:

```powershell
git check-ignore -v .env
```

Tarayici yerel `.env` dosyalarini da inceleyebilir; Git'in disladigi bir dosya yerelde yine sizinti adayi olabilir.

## Colab Secrets deneyi

1. [Google Colab](https://colab.research.google.com/) web sitesinde `colab_secrets.ipynb` dosyasini ac/yukle.
2. Secrets bolumune `DEMO_API_KEY` adi ve `SADECE_SAHTE_DEMO_DEGERI` degeriyle kayit ekle.
3. Bu notebook icin erisimi ac ve kod hucresini calistir. Deger yazdirilmadan okundugu mesaji gelmeli.
4. Erisimi kapatip yeniden calistir; erisim uyarisini gozlemle.
5. Kendi gozlemini NOTLAR.md'ye yaz. Deger gizliyken ekran goruntusu al.

22 Aralik 2026 tarihinde Colab web arayuzunde denendi. Erisim acikken sahte deger okundu, deger yazdirilmadi. Erisim kapaliyken izin isteyen pencere acildi; izin verilmediginde TimeoutException alindi ve deger okunamadi.

## Proje belgeleri

- [Akis semasi](docs/akis_semasi.png)
- [Rapor](rapor.pdf)
- [Bes maddelik eylem plani](EYLEM_PLANI.md)
- [Calisma notlari](NOTLAR.md)

## Sunum yedegi

Sunum dosyasina calisan programin tam ekran goruntusunu veya 15 saniyelik ekran kaydini ekle.

## Sinirliliklar

1. Regex sadece metin bicimini tanir; anahtarin gercek, aktif veya yetkili oldugunu belirlemez. Yanlis alarm olabilir.
2. Tum anahtar bicimleri kapsanmaz. AWS secret access key, ozel OpenAI bicimleri, bolunmus/sifrelenmis degerler kacabilir. OpenAI deseni kasitli olarak genistir; baska `sk-` tokenlari da eslesebilir.
3. Yalnizca kodda listelenen uzantilar ve `.env` ile baslayan UTF-8 dosyalari taranir. PDF, resim, arsiv ve diger kodlamalar desteklenmez.
4. 1 MB ustu ve okunamayan dosyalar atlanir, raporda belirtilir. Sembolik baglantilar ve belirli klasorler atlanir.
5. Git commit gecmisi, uzak depolar ve gercek bulut hesaplari taranmaz. `.gitignore` kurallari genel olarak yorumlanmaz; tarayicinin kendi dislama listesi vardir.

## Kaynaklar

Asagidaki resmi kaynaklara erisim tarihi 15 Aralik 2026.

- [Python re / regex](https://docs.python.org/3/library/re.html)
- [python-dotenv kullanim belgesi](https://bbc2.github.io/python-dotenv/)
- [Colab userdata kaynak kodu ve hata turleri](https://github.com/googlecolab/colabtools/blob/main/google/colab/userdata.py)
- [GitHub sizan anahtar icin mudahale rehberi](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret)

Kod ve belgeler yapay zeka yardimiyla hazirlandi. Sunumdan once her blogu anlayip kendi deneylerini tamamla.
