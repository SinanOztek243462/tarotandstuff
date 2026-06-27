from flask import Flask, request, jsonify
from flask_cors import CORS
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
import google.generativeai as genai
import datetime
import os
import json

app = Flask(__name__)
# Tüm domainlerden (mobil, masaüstü, web) gelecek isteklere izin ver (Cross-Origin)
CORS(app)

# MANUEL .ENV YÜKLEME
# python-dotenv paketi olmadan .env dosyasını elle okuyoruz
env_path = os.path.join(os.path.dirname(__file__), ".env")
if os.path.exists(env_path):
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                parts = line.split("=", 1)
                if len(parts) == 2:
                    os.environ[parts[0].strip()] = parts[1].strip()

# LLM AYARLARI
GOOGLE_API_KEY = os.environ.get("GEMINI_API_KEY", "DUMMY_KEY_FOR_NOW")
genai.configure(api_key=GOOGLE_API_KEY)

def generate_content_with_fallback(prompt, generation_config=None):
    models_to_try = [
        "models/gemini-flash-lite-latest",
        "models/gemini-2.5-flash-lite",
        "models/gemini-2.0-flash-lite",
        "models/gemini-flash-latest",
        "models/gemini-2.5-flash"
    ]
    
    last_err = Exception("Bilinmeyen model hatası")
    for model_name in models_to_try:
        try:
            m = genai.GenerativeModel(model_name)
            if generation_config:
                response = m.generate_content(prompt, generation_config=generation_config)
            else:
                response = m.generate_content(prompt)
            print(f"Başarılı model kullanımı: {model_name}")
            return response
        except Exception as e:
            last_err = e
            err_str = str(e)
            print(f"Model {model_name} hatası:", err_str[:150])
            continue
            
    raise last_err

# VERİTABANI AYARLARI
DB_URL = "sqlite:///tarot_master.db"
engine = create_engine(DB_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# --- VERİTABANI ŞEMASI ---

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    google_id = Column(String(255), unique=True, index=True, nullable=True)
    email = Column(String(255), unique=True, index=True, nullable=True)
    full_name = Column(String(255))
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    activities = relationship("UserActivity", back_populates="user")
    readings = relationship("ReadingHistory", back_populates="user")

class UserActivity(Base):
    __tablename__ = "user_activities"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    module = Column(String(50)) # 'tarot', 'astrology', 'dream'
    action_type = Column(String(50))
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    user = relationship("User", back_populates="activities")

class ReadingHistory(Base):
    __tablename__ = "readings_history"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    module = Column(String(50))
    prompt_text = Column(Text)
    response_text = Column(Text)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    user = relationship("User", back_populates="readings")

class AstrologyCache(Base):
    __tablename__ = "astrology_cache"
    id = Column(Integer, primary_key=True, index=True)
    sign = Column(String(50), index=True)
    date_str = Column(String(20), index=True) # 'YYYY-MM-DD'
    daily_content = Column(Text)
    weekly_content = Column(Text)
    monthly_content = Column(Text)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# Tabloları oluştur
Base.metadata.create_all(bind=engine)

# --- API ENDPOINTLERİ ---

@app.route('/api/auth', methods=['POST'])
def authenticate():
    data = request.json
    db = SessionLocal()
    
    # Mock kullanıcı oluştur veya bul
    user = db.query(User).filter(User.email == "guest@tarotmaster.local").first()
    if not user:
        user = User(email="guest@tarotmaster.local", full_name="Misafir Kullanıcı")
        db.add(user)
        db.commit()
        db.refresh(user)
        
    db.close()
    return jsonify({"token": f"mock_jwt_{user.id}", "user_id": user.id, "name": user.full_name})

@app.route('/api/tarot/reading', methods=['POST'])
def generate_tarot_reading():
    body = request.json
    cards = body.get('cards', [])
    theme = body.get('theme', 'general')
    question = body.get('question', '')
    persona = body.get('persona', 'standard')

    # Persona Prompt Mantığı
    persona_prompt = "Sen yetenekli, derin görgülü ve empatik bir Tarot okuyucususun."
    if persona == "dark_mage":
        persona_prompt = "Sen 'Karanlık Büyücü' adlı bir Tarot kahinisin. Çok sert, acımasız, gizlenen sırları yüzüne vuran, gölge yanları ortaya çıkaran, ürkütücü ve aşırı dürüst bir dille fal bakıyorsun."
    elif persona == "love_goddess":
        persona_prompt = "Sen 'Aşk Tanrıçası' adlı bir Tarot kahinisin. Tamamen romantizm, kalbin gizemleri, tutku, afrodizyak enerjiler ve sevgi üzerine şiirsel, davetkar ve çok sıcak bir dille fal bakıyorsun."
    elif persona == "shaman":
        persona_prompt = "Sen 'Bilge Şaman' adlı bir Tarot kahinisin. Doğa, ruhsal şifa, felsefi derinlik, ataların ruhları ve evrensel enerjiler üzerinden çok bilgece ve huzur veren bir dille fal bakıyorsun."

    # Kartları düzgün bir formatta birleştir
    cards_text = ""
    for card in cards:
        orientation = "Düz" if card.get('upright', True) else "Ters"
        position = card.get('positionLabel', 'Belirtilmemiş')
        cards_text += f"- {card['name']} ({orientation}) [Pozisyon: {position}]\n"

    # Yapay zekaya verilecek Prompt'u hazırla
    system_prompt = f"""
{persona_prompt}
Kullanıcı senden '{theme}' teması üzerine bir fal istiyor.
Kullanıcının özel sorusu/niyeti: {question}

Kullanıcı şu kartları çekti:
{cards_text}

Lütfen bu kartların anlamlarını, kullanıcının sorusunu ve kendi kâhin karakterini (personanı) harmanlayarak, ona uzun, büyüleyici ve destansı bir Tarot falı bak. 
Metnin tamamı HTML formatında olmalıdır. Başlıklar için <h3>, paragraflar için <p>, vurgular için <strong> veya <em> kullan.
Kesinlikle markdown kod blokları (```html) veya başka bir açıklama ekleme, sadece saf HTML çıktısı ver.
"""

    if GOOGLE_API_KEY == "DUMMY_KEY_FOR_NOW" or not GOOGLE_API_KEY:
        # API key yoksa mock cevap dön
        mock_response = f"""
        <p>Görünen o ki yıldızların ve kartların rehberliğine başvurmuşsunuz.</p>
        <p>Sorduğunuz <b>"{question}"</b> sorusu için kartlar fısıldamaya başladı...</p>
        <p>API Anahtarınız girilmediği için bu sahte bir yanıttır. Lütfen <code>.env</code> dosyasındaki <b>GEMINI_API_KEY</b> değerini güncelleyin.</p>
        """
        return jsonify({"reading": mock_response})

    try:
        response = generate_content_with_fallback(system_prompt)
        reading_html = response.text
        return jsonify({"reading": reading_html})
    except Exception as e:
        print("Tarot LLM Hatası:", e)
        return jsonify({"error": f"Okuma sırasında evrensel bir dalgalanma oldu: {str(e)}"}), 500

@app.route('/api/astrology/reading', methods=['POST'])
def generate_astrology_reading():
    data = request.json
    sign = data.get("sign")
    
    if not sign:
        return jsonify({"error": "Burç ismi eksik."}), 400

    # Önbellek kontrolü
    db = SessionLocal()
    today_str = datetime.date.today().isoformat()
    
    try:
        cached = db.query(AstrologyCache).filter(
            AstrologyCache.sign == sign,
            AstrologyCache.date_str == today_str
        ).first()
        
        if cached:
            db.close()
            return jsonify({
                "daily": cached.daily_content,
                "weekly": cached.weekly_content,
                "monthly": cached.monthly_content
            })
    except Exception as e:
        print("Önbellek okuma hatası:", e)
        # Önbellek okunamadıysa devam edip API'yi çağıracağız

    prompt = f"""
Sen bilge ve derin görülü bir astrologsun. 
{sign} burcu için bugün/bu hafta/bu ay geçerli olan enerjileri analiz et.

Lütfen aşağıdaki üç bölümü ayrı ayrı açıkla:
1. Günlük Yorum (daily): Bugünün yıldız hareketleri ve etkisi.
2. Haftalık Yorum (weekly): Bu haftanın genel enerjileri, şanslı alanları ve dikkat edilmesi gerekenler.
3. Aylık Yorum (monthly): Bu ayın karmik döngüleri, kariyer, aşk ve sağlık eğilimleri.

Her yorumu mistik, ilham verici ve yol gösterici bir dille yaz. HTML formatı kullanma, sadece paragraflar halinde düz metin olarak dön.
Yanıtını JSON formatında şu anahtarlarla dön:
{{
  "daily": "Günlük yorum metni buraya",
  "weekly": "Haftalık yorum metni buraya",
  "monthly": "Aylık yorum metni buraya"
}}
Yanıtın sadece geçerli bir JSON nesnesi olmalı, ek açıklama yazma.
"""

    if GOOGLE_API_KEY == "DUMMY_KEY_FOR_NOW" or not GOOGLE_API_KEY:
        db.close()
        return jsonify({
            "daily": f"{sign} burcu için sahte günlük yorum. API Anahtarınız eksik.",
            "weekly": f"{sign} burcu için sahte haftalık yorum. API Anahtarınız eksik.",
            "monthly": f"{sign} burcu için sahte aylık yorum. API Anahtarınız eksik."
        })

    try:
        # JSON formatında çıktı almak için response_mime_type kullanıyoruz
        response = generate_content_with_fallback(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        result_json = json.loads(response.text.strip())
        
        # Önbelleğe kaydet
        try:
            new_cache = AstrologyCache(
                sign=sign,
                date_str=today_str,
                daily_content=result_json.get("daily", ""),
                weekly_content=result_json.get("weekly", ""),
                monthly_content=result_json.get("monthly", "")
            )
            db.add(new_cache)
            db.commit()
        except Exception as cache_err:
            print("Önbellek kaydetme hatası:", cache_err)
            
        db.close()
        return jsonify(result_json)
    except Exception as e:
        db.close()
        print("Astroloji LLM Hatası:", e)
        return jsonify({"error": f"Astroloji yorumu oluşturulamadı: {str(e)}"}), 500

@app.route('/api/dream/reading', methods=['POST'])
def generate_dream_reading():
    data = request.json
    dream_text = data.get("dreamText")
    
    if not dream_text:
        return jsonify({"error": "Rüya metni eksik."}), 400

    prompt = f"""
Sen bilinçaltı analizi, sembolizm ve ezoterizm konusunda uzman mistik bir rüya yorumcususun.
Kullanıcı rüyasını şu şekilde tarif etti:
"{dream_text}"

Lütfen bu rüyayı şu açılardan derinlemesine analiz et:
1. Öne çıkan anahtar semboller ve anlamları.
2. Bilinçaltının kullanıcıya vermek istediği mesaj veya uyarılar.
3. Duygusal yansımalar ve ruhsal tavsiyeler.

Yorumun bilgece, merak uyandırıcı ve şifa verici bir tonda olmalı.
Yanıtını HTML formatında tag'lerle (<b>, <br>, <p>, <ul>, <li>) yapılandırılmış şekilde dön ki arayüzde doğrudan gösterebilelim.
"""

    if GOOGLE_API_KEY == "DUMMY_KEY_FOR_NOW" or not GOOGLE_API_KEY:
        return jsonify({"reading": f"<p>API Anahtarınız girilmediği için rüyanız yorumlanamadı. Rüyanız: <em>\"{dream_text}\"</em></p>"})

    try:
        response = generate_content_with_fallback(prompt)
        reading_html = response.text
        return jsonify({"reading": reading_html})
    except Exception as e:
        print("Rüya LLM Hatası:", e)
        return jsonify({"error": f"Rüya yorumlanırken bir hata oluştu: {str(e)}"}), 500

if __name__ == '__main__':
    print("Evrensel Tarot Backend Başlatıldı (Port: 5000)")
    app.run(host='0.0.0.0', port=5000, debug=True)
