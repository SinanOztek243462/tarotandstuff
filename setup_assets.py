import os
import urllib.request
import time

def download_file(url, dest):
    try:
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        )
        with urllib.request.urlopen(req) as response:
            with open(dest, 'wb') as f:
                f.write(response.read())
        print(f"Başarıyla indirildi: {os.path.basename(dest)}")
        return True
    except Exception as e:
        print(f"Hata oluştu ({url}): {e}")
        return False

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    cards_dir = os.path.join(base_dir, 'assets', 'cards')
    os.makedirs(cards_dir, exist_ok=True)
    
    # 1. Kart arkası (card-back) görselini indir (Unsplash'ten şık bir kozmik desen)
    print("Kart arkası görseli indiriliyor...")
    card_back_url = "https://images.unsplash.com/photo-1579783902614-a3fb3927b6a5?q=80&w=300&auto=format&fit=crop"
    card_back_path = os.path.join(base_dir, 'assets', 'card-back.png')
    download_file(card_back_url, card_back_path)
    
    # 2. 78 Tarot Kartı Görselini indir
    # Github URL formatı:
    # Major: m00.jpg - m21.jpg -> 0.jpg - 21.jpg olarak kaydedilecek
    # Cups: c01.jpg - c14.jpg -> c1.jpg - c14.jpg olarak kaydedilecek
    # Wands: w01.jpg - w14.jpg -> w1.jpg - w14.jpg olarak kaydedilecek
    # Swords: s01.jpg - s14.jpg -> s1.jpg - s14.jpg olarak kaydedilecek
    # Pentacles: p01.jpg - p14.jpg -> p1.jpg - p14.jpg olarak kaydedilecek
    
    download_list = []
    
    # Major Arcana
    for i in range(22):
        src_name = f"m{i:02d}.jpg"
        dest_name = f"{i}.jpg"
        download_list.append((src_name, dest_name))
        
    # Minor Arcana Suits
    suits = ['c', 'w', 's', 'p']
    for suit in suits:
        for i in range(1, 15):
            src_name = f"{suit}{i:02d}.jpg"
            dest_name = f"{suit}{i}.jpg"
            download_list.append((src_name, dest_name))
            
    print(f"Toplam {len(download_list)} tarot kartı görseli indiriliyor...")
    
    success_count = 0
    for src_name, dest_name in download_list:
        url = f"https://raw.githubusercontent.com/metabismuth/tarot-json/master/cards/{src_name}"
        dest = os.path.join(cards_dir, dest_name)
        
        if os.path.exists(dest):
            print(f"Zaten mevcut: {dest_name}")
            success_count += 1
            continue
            
        success = download_file(url, dest)
        if success:
            success_count += 1
        time.sleep(0.05) # Hızlı indirme için bekleme süresini kısalttık
        
    print(f"İşlem tamamlandı. {success_count}/{len(download_list)} kart başarıyla yerel olarak indirildi.")

if __name__ == "__main__":
    main()
