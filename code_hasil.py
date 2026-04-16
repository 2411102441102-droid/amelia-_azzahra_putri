import webbrowser
import urllib.parse

BASE_URL = "https://wa.me/"

def get_user_input():
    phone_number = input("Masukkan nomor: ").strip()
    message = input("Masukkan pesan: ").strip()
    return phone_number, message

def create_whatsapp_url(phone_number, message):
    encoded_message = urllib.parse.quote(message)
    return f"{BASE_URL}{phone_number}?text={encoded_message}"

def open_whatsapp(url):
    webbrowser.open(url)

def main():
    phone_number, message = get_user_input()

    if not phone_number or not message:
        print("Nomor dan pesan tidak boleh kosong!")
        return

    url = create_whatsapp_url(phone_number, message)
    open_whatsapp(url)

if __name__ == "__main__":
    main()