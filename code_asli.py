import webbrowser
import urllib.parse

BASE_URL = "https://wa.me/"

phone = input("Nomor: ").strip()
msg = input("Pesan: ").strip()

if phone and msg:
    url = BASE_URL + phone + "?text=" + urllib.parse.quote(msg)
    webbrowser.open(url)