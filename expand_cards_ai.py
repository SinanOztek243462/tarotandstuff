import os
import json
import time
import google.generativeai as genai

# Manuel .env yükleme
env_path = os.path.join(os.path.dirname(__file__), ".env")
if os.path.exists(env_path):
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                parts = line.split("=", 1)
                if len(parts) == 2:
                    os.environ[parts[0].strip()] = parts[1].strip()

GOOGLE_API_KEY = os.environ.get("GEMINI_API_KEY")
if not GOOGLE_API_KEY:
    print("HATA: .env dosyasında GEMINI_API_KEY bulunamadı!")
    exit(1)

genai.configure(api_key=GOOGLE_API_KEY)
models_to_try = ["models/gemini-2.5-flash-lite", "models/gemini-flash-lite-latest"]
model_idx = 0
model = genai.GenerativeModel(models_to_try[model_idx])

cards_path = os.path.join(os.path.dirname(__file__), "cards.json")
with open(cards_path, "r", encoding="utf-8") as f:
    cards = json.load(f)

total_cards = len(cards)
print(f"Toplam {total_cards} kartın anlamları derinleştiriliyor. Başlıyoruz...")

for i, (key, data) in enumerate(cards.items()):
    if data.get("is_expanded", False):
        print(f"[{i+1}/{total_cards}] {data['name']} zaten derinleştirilmiş, geçiliyor.")
        continue
        
    print(f"[{i+1}/{total_cards}] {data['name']} için destansı açıklamalar yazılıyor...")
    
    prompt = f"""
Sen mistik, ezoterik ve psikolojik derinliği olan bir Tarot uzmanısın.
Görev: '{data['name']}' kartının Düz ve Ters anlamlarını detaylandırarak uzun birer ansiklopedi metnine çevirmek.
Aşağıdaki JSON formatında bir çıktı ver. SADECE JSON VER, markdown (```json) kullanma, fazladan yazı yazma!
Her bir alan (general, love, career) en az 4 cümlelik şiirsel, derin, felsefi ve çok detaylı bir yorum içermelidir.

Kartın Adı: {data['name']}
Kartın İngilizce Adı: {data['englishName']}
Mevcut Anahtar Kelimeleri (Düz): {', '.join(data['upright']['keywords'])}
Mevcut Anahtar Kelimeleri (Ters): {', '.join(data['reversed']['keywords'])}

ÇIKTI FORMATI:
{{
  "upright": {{
    "general": "Düz genel anlamı...",
    "love": "Düz aşk anlamı...",
    "career": "Düz kariyer anlamı..."
  }},
  "reversed": {{
    "general": "Ters genel anlamı...",
    "love": "Ters aşk anlamı...",
    "career": "Ters kariyer anlamı..."
  }}
}}
"""
    
    max_retries = 5
    for attempt in range(max_retries):
        try:
            response = model.generate_content(prompt)
            text = response.text.replace('```json', '').replace('```', '').strip()
            new_data = json.loads(text)
            
            cards[key]["upright"]["general"] = new_data["upright"]["general"]
            cards[key]["upright"]["love"] = new_data["upright"]["love"]
            cards[key]["upright"]["career"] = new_data["upright"]["career"]
            
            cards[key]["reversed"]["general"] = new_data["reversed"]["general"]
            cards[key]["reversed"]["love"] = new_data["reversed"]["love"]
            cards[key]["reversed"]["career"] = new_data["reversed"]["career"]
            
            cards[key]["is_expanded"] = True
            
            with open(cards_path, "w", encoding="utf-8") as f:
                json.dump(cards, f, ensure_ascii=False, indent=2)
                
            print(f"  -> Başarılı!")
            break # Başarılı olduysa döngüden çık
            
        except Exception as e:
            err_str = str(e)
            print(f"  -> Hata oluştu (Deneme {attempt+1}/{max_retries}): {err_str[:100]}...")
            if "429" in err_str or "quota" in err_str.lower():
                print("  -> Rate limit aşıldı! 25 saniye bekleniyor...")
                time.sleep(25)
                # Alternatif modele geç
                if "quota" in err_str.lower():
                    model_idx = (model_idx + 1) % len(models_to_try)
                    print(f"  -> Alternatif modele geçiliyor: {models_to_try[model_idx]}")
                    model = genai.GenerativeModel(models_to_try[model_idx])
            else:
                # Başka bir hataysa 2 saniye bekleyip tekrar dene
                time.sleep(2)
        
    # Her istek arasında 5 saniye bekle ki Google bizi engellemesin
    time.sleep(5)

print("MÜKEMMEL! Bütün kütüphane başarıyla bir Tarot Ansiklopedisine dönüştürüldü!")
