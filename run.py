import http.server
import socketserver
import os
import sys
import threading
import subprocess
import webbrowser
import socket

def get_free_port():
    # 8000 ile 8100 arasında boş bir port bulmaya çalış
    for port in range(8000, 8100):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.bind(('127.0.0.1', port))
            s.close()
            return port
        except OSError:
            continue
    # Olmazsa işletim sistemine boş port seçtir
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('', 0))
    port = s.getsockname()[1]
    s.close()
    return port

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Sunucu kök dizinini dosya konumu olarak ayarla
        base_dir = os.path.dirname(os.path.abspath(__file__))
        super().__init__(*args, directory=base_dir, **kwargs)

    def log_message(self, format, *args):
        # Konsolu kirletmemek için istek loglarını sessize alıyoruz
        pass

    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def start_server(port):
    handler = QuietHandler
    # 127.0.0.1 (localhost) dışından erişimi engelleyerek güvenliği artırıyoruz
    with socketserver.TCPServer(("127.0.0.1", port), handler) as httpd:
        httpd.serve_forever()

def main():
    port = get_free_port()
    
    # Sunucuyu arka planda (daemon thread) başlat
    server_thread = threading.Thread(target=start_server, args=(port,), daemon=True)
    server_thread.start()
    
    # Backend API'yi başlat (api.py)
    print("Arka plan AI servisi (api.py) başlatılıyor...")
    subprocess.Popen([sys.executable, "api.py"])

    
    # Windows'ta Google Chrome yollarını tara
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe")
    ]
    
    chrome_exe = None
    for path in chrome_paths:
        if os.path.exists(path):
            chrome_exe = path
            break
            
    url = f"http://127.0.0.1:{port}"
    
    if chrome_exe:
        print(f"Tarot Master '{url}' adresinde başlatılıyor (Uygulama Modu)...")
        # Chrome'u çerçevesiz bağımsız pencere modunda çalıştır (senkronize bloke eder)
        try:
            subprocess.run([chrome_exe, f"--app={url}"], check=True)
            print("Pencere açıldı. Sunucu arka planda çalışmaya devam ediyor.")
            keep_alive()
        except Exception as e:
            # Hata oluşursa normal tarayıcıda aç
            print(f"Chrome başlatılamadı, varsayılan tarayıcı kullanılıyor. Hata: {e}")
            webbrowser.open(url)
            keep_alive()
    else:
        # Chrome bulunamadıysa varsayılan tarayıcıda aç
        print(f"Chrome bulunamadı. Tarot Master varsayılan tarayıcıda açılıyor: {url}")
        webbrowser.open(url)
        keep_alive()

def keep_alive():
    print("Tarot Master çalışıyor... Durdurmak için Ctrl+C tuşlarına basın.")
    try:
        import time
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nSunucu durduruldu.")

if __name__ == "__main__":
    # Konsol penceresinin kapanmaması veya hata yönetimi için ana akış
    try:
        main()
    except Exception as e:
        print(f"Başlatma hatası: {e}")
        input("Çıkmak için Enter tuşuna basın...")
