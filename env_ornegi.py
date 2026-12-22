# Once .env.example dosyasini .env adi ile kopyala.
import os
from pathlib import Path
from dotenv import load_dotenv

dosya = Path(__file__).resolve().parent / ".env"
if not dosya.exists():
    print("Once .env.example dosyasini .env adi ile kopyala.")
else:
    load_dotenv(dosya)
    anahtar = os.getenv("DEMO_API_KEY")
    if anahtar:
        print("Demo degeri .env/ortam degiskeninden okundu. Deger ekrana yazilmadi.")
    else:
        print("DEMO_API_KEY bulunamadi.")
