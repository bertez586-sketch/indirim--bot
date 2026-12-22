import urllib.request, re, json, os, time

SIFRE = os.environ["SIFRE"]
GRUP = "-1005945103863"

def urunler():
    adres = "https://cuzdandostu.com.tr/canli?x=" + str(int(time.time()))
    istek = urllib.request.Request(adres, headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"})
    sayfa = urllib.request.urlopen(istek, timeout=20).read().decode("utf-8", "ignore")
    kodlar = []
    for k in re.findall(r'href="/([A-Z0-9]{6})"', sayfa):
        if k not in kodlar:
            kodlar.append(k)
    return kodlar

def gonder(k):
    mesaj = "Yeni indirim!\nhttps://cuzdandostu.com.tr/" + k
    veri = json.dumps({"chat_id": GRUP, "text": mesaj}).encode()
    r = urllib.request.Request("https://api.telegram.org/bot" + SIFRE + "/sendMessage", data=veri, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(r, timeout=20)

eski = json.load(open("gorulen.json")) if os.path.exists("gorulen.json") else urunler()
print("Basladi, bilinen:", len(eski), eski[:3], flush=True)
baslangic = time.time()
while time.time() - baslangic < 21000:
    try:
        yeni = urunler()
        print("Bakildi:", len(yeni), yeni[:3], flush=True)
        for k in reversed(yeni):
            if k not in eski:
                gonder(k)
                print("Gonderildi:", k, flush=True)
        if yeni:
            eski = yeni
            json.dump(eski, open("gorulen.json", "w"))
    except Exception as e:
        print("Hata:", e, flush=True)
    time.sleep(30)
