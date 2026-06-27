import requests
import json
import time

API_URL = "http://localhost:5000/api/tarot/reading"

test_payload = {
    "theme": "Aşk",
    "question": "Beni neler bekliyor?",
    "cards": [
        {"name": "Aşıklar", "positionLabel": "Geçmiş", "upright": True},
        {"name": "Ölüm", "positionLabel": "Gelecek", "upright": False}
    ]
}

print(f"API'ye istek gönderiliyor... (Zaman aşımı yok, Gemini'yi bekliyoruz)")
start_time = time.time()
try:
    response = requests.post(API_URL, json=test_payload)
    elapsed = time.time() - start_time
    
    print(f"\nSüre: {elapsed:.2f} saniye")
    print(f"HTTP Durum Kodu: {response.status_code}")
    print("\nYANIT:\n", response.text[:500])

except Exception as e:
    print(f"\nHATA: {str(e)}")
