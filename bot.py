import urllib.request, re, json, os, html

SIFRE = "9212178190:AAFjCYS-7iwR8V3YHxpKQJcKnOq24MWbg1o"
GRUP = "-1005945103863"

istek = urllib.request.Request("https://cuzdandostu.com.tr/canli", headers={"User-Agent": "Mozilla/5.0"})
sayfa = urllib.request.urlopen(istek).read().decode("utf-8", "ignore")

kodlar = []
for k in re.findall(r'href="/([A-Z0-9]{6})"', sayfa):
    if k not in kodlar:
        kodlar.append(k)
print("Bulunan:", kodlar)

if os.path.exists("gorulen.json"):
    eski = json.load(open("gorulen.json"))
else:
    eski = None

if eski is not None:
    for k in reversed(kodlar):
        if k not in eski:
            mesaj = "Yeni indirim!\nhttps://cuzdandostu.com.tr/" + k
            veri = json.dumps({"chat_id": GRUP, "text": mesaj}).encode()
            r = urllib.request.Request("https://api.telegram.org/bot" + SIFRE + "/sendMessage", data=veri, headers={"Content-Type": "application/json"})
            print(urllib.request.urlopen(r).read())

json.dump(kodlar, open("gorulen.json", "w"))
