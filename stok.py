import requests
import os

# Ayarlar (Linkin sonuna rastgele sayı ekleyerek önbelleği aşıyoruz)
URUN_URL = "https://www.zara.com/tr/tr/kapitone-relaxed-fit-ceket-p03918415.html?v1=462544782"
TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def telegram_mesaj_at(mesaj):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHAT_ID, "text": mesaj})

def stok_ara():
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    response = requests.get(URUN_URL, headers=headers)
    if '"size":"M"' in response.text and '"availability":"in_stock"' in response.text:
        return True
    return False

if stok_ara():
    telegram_mesaj_at(f"🔥 MÜJDE! Zara Ceket M Beden Stokta!\n\nLink: {URUN_URL}")
    print("Stok bulundu!")
else:
    print("Stok yok.")
