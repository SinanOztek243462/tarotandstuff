import os

filepath = 'd:/tarot master/renderer.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove the first revealAllCards function (from 'async function revealAllCards() {' to its closing '}')
start_str = 'async function revealAllCards() {'
end_str = '}\n\n// Global olarak tetiklenebilmesi için event listener'
start_idx = content.find(start_str)
end_idx = content.find(end_str, start_idx)
if start_idx != -1 and end_idx != -1:
    content = content[:start_idx] + content[end_idx:]

# 2. Replace the second revealAllCards
old_reveal = '''function revealAllCards() {
  const max = wizardState.cardsCount;
  for (let i = 0; i < max; i++) {
    const cardInner = document.getElementById(`card-inner-${i}`);
    if (cardInner && !cardInner.classList.contains('flipped')) {
      flipCard(i);
    }
  }

  // Kart Sinerji Analizi Yap
  analyzeSynergies();
  
  // Okumayı geçmişe kaydet
  saveToHistory();

  // Yorumlama butonunu gizle
  document.getElementById('reading-footer').style.display = 'none';
}'''

new_reveal = '''async function revealAllCards() {
  const max = wizardState.cardsCount;
  for (let i = 0; i < max; i++) {
    const cardInner = document.getElementById(`card-inner-${i}`);
    if (cardInner && !cardInner.classList.contains('flipped')) {
      flipCard(i);
    }
  }

  analyzeSynergies();
  saveToHistory(); // Bu sadece kart isimlerini locale atıyor (arayüz için).
  document.getElementById('reading-footer').style.display = 'none';

  // --- API ISTEGI VE POPUP ---
  const resultModal = document.getElementById('reading-result-modal');
  const spinner = document.getElementById('loading-spinner');
  const contentDiv = document.getElementById('llm-reading-content');
  const saveBtn = document.getElementById('btn-save-reading');
  
  resultModal.classList.add('active');
  spinner.style.display = 'block';
  contentDiv.style.display = 'none';
  if(saveBtn) saveBtn.style.display = 'none'; // Otomatik profil kaydi

  const payload = {
    theme: wizardState.theme,
    question: wizardState.question.q,
    cards: currentDrawData.map(c => ({
      name: c.card.name,
      positionLabel: c.positionLabel,
      upright: c.upright
    }))
  };

  await new Promise(resolve => setTimeout(resolve, 3000));

  try {
    const response = await fetch('http://localhost:5000/api/tarot/reading', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    
    if(!response.ok) throw new Error(`HTTP Error: ${response.status}`);
    const data = await response.json();
    
    if(data.error) {
      contentDiv.innerHTML = `<p style="color: var(--danger)">Hata: ${data.error}</p>`;
    } else {
      contentDiv.innerHTML = data.reading;
      
      let tHist = JSON.parse(localStorage.getItem('tarot_history_tarot')) || [];
      tHist.unshift({
        date: new Date().toISOString(),
        title: THEME_CONFIG[wizardState.theme]?.title || "Tarot Açılımı",
        question: wizardState.question?.q || "",
        cards: currentDrawData.map(c => ({
          id: c.card.id,
          name: c.card.name,
          upright: c.upright
        })),
        reading: data.reading
      });
      localStorage.setItem('tarot_history_tarot', JSON.stringify(tHist));
    }
  } catch (error) {
    console.error("Backend error:", error);
    contentDiv.innerHTML = `<p style="color: var(--danger)">Sunucu bağlantısı kurulamadı. Lütfen API servisinin çalıştığından emin olun.</p>`;
  } finally {
    spinner.style.display = 'none';
    contentDiv.style.display = 'block';
  }
}'''

content = content.replace(old_reveal, new_reveal)

# 3. Update Dream Reading to use the Popup
old_dream_fetch = '''dreamInputArea.style.display = 'none';
    dreamResultArea.style.display = 'block';
    
    dreamContent.innerHTML = `
      <div style="text-align: center; padding: 20px;">
        <i class="fa-solid fa-spinner fa-spin fa-2x" style="color: var(--gold); margin-bottom: 10px;"></i>
        <p style="color: var(--gold); font-family: var(--font-serif);">Bilinçaltınızın sembolleri çözümleniyor, yıldızlar rehberlik ediyor...</p>
      </div>
    `;
    
    try {
      const response = await fetch('http://localhost:5000/api/dream/reading', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ dreamText: dreamText })
      });
      
      if (!response.ok) throw new Error(`HTTP Error: ${response.status}`);
      
      const data = await response.json();
      
      if (data.error) {
        dreamContent.innerHTML = `<p style="color: var(--danger)">Hata: ${data.error}</p>`;
      } else {
        dreamContent.innerHTML = data.reading;
        
        // Rüya geçmişini otomatik kaydet
        let dHist = JSON.parse(localStorage.getItem('tarot_history_dream')) || [];
        dHist.unshift({
          date: new Date().toISOString(),
          dreamText: dreamText,
          reading: data.reading
        });
        localStorage.setItem('tarot_history_dream', JSON.stringify(dHist));
      }
    } catch (error) {
      console.error("Rüya yorumu hatası:", error);
      dreamContent.innerHTML = `<p style="color: var(--danger)">Sunucu bağlantısı kurulamadı. Lütfen API servisinin çalıştığından emin olun.</p>`;
    }'''

new_dream_fetch = '''const resultModal = document.getElementById('reading-result-modal');
    const spinner = document.getElementById('loading-spinner');
    const contentDiv = document.getElementById('llm-reading-content');
    const saveBtn = document.getElementById('btn-save-reading');
    
    // Popup aç ve yükleniyor göster
    resultModal.classList.add('active');
    spinner.style.display = 'block';
    contentDiv.style.display = 'none';
    if(saveBtn) saveBtn.style.display = 'none';

    try {
      const response = await fetch('http://localhost:5000/api/dream/reading', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ dreamText: dreamText })
      });
      
      if (!response.ok) throw new Error(`HTTP Error: ${response.status}`);
      const data = await response.json();
      
      if (data.error) {
        contentDiv.innerHTML = `<p style="color: var(--danger)">Hata: ${data.error}</p>`;
      } else {
        contentDiv.innerHTML = data.reading;
        
        let dHist = JSON.parse(localStorage.getItem('tarot_history_dream')) || [];
        dHist.unshift({
          date: new Date().toISOString(),
          dreamText: dreamText,
          reading: data.reading
        });
        localStorage.setItem('tarot_history_dream', JSON.stringify(dHist));
        dreamTextarea.value = ''; // Yorum bitince temizle
      }
    } catch (error) {
      contentDiv.innerHTML = `<p style="color: var(--danger)">Sunucu bağlantısı kurulamadı. Lütfen API servisinin çalıştığından emin olun.</p>`;
    } finally {
      spinner.style.display = 'none';
      contentDiv.style.display = 'block';
    }'''

content = content.replace(old_dream_fetch, new_dream_fetch)

# 4. Update History Items to have a "Read Full" button instead of full text scrolling
old_tarot_hist = '''<div style="background: rgba(0,0,0,0.3); padding: 15px; border-radius: 8px; border-left: 3px solid var(--gold); font-size: 13px; color: var(--text-light); line-height: 1.6; max-height: 200px; overflow-y: auto;">
            ${item.reading}
          </div>'''

new_tarot_hist = '''<div style="margin-top: 10px;">
            <button class="btn btn-outline" onclick="openHistoryReading(${index}, 'tarot')"><i class="fa-solid fa-book-open"></i> Falı Tam Ekran Oku</button>
          </div>'''

old_dream_hist = '''<div style="background: rgba(0,0,0,0.3); padding: 15px; border-radius: 8px; border-left: 3px solid var(--gold); font-size: 13px; color: var(--text-light); line-height: 1.6; max-height: 200px; overflow-y: auto;">
            ${item.reading}
          </div>'''
          
new_dream_hist = '''<div style="margin-top: 10px;">
            <button class="btn btn-outline" onclick="openHistoryReading(${index}, 'dream')"><i class="fa-solid fa-book-open"></i> Yorumu Tam Ekran Oku</button>
          </div>'''

content = content.replace(old_tarot_hist, new_tarot_hist)
content = content.replace(old_dream_hist, new_dream_hist)

# 5. Add openHistoryReading function at the end
open_history_fn = '''\n\nwindow.openHistoryReading = function(index, type) {
  const resultModal = document.getElementById('reading-result-modal');
  const contentDiv = document.getElementById('llm-reading-content');
  const spinner = document.getElementById('loading-spinner');
  const saveBtn = document.getElementById('btn-save-reading');
  
  resultModal.classList.add('active');
  spinner.style.display = 'none';
  if(saveBtn) saveBtn.style.display = 'none';
  contentDiv.style.display = 'block';

  let historyList = [];
  if (type === 'tarot') {
    historyList = JSON.parse(localStorage.getItem('tarot_history_tarot')) || [];
  } else {
    historyList = JSON.parse(localStorage.getItem('tarot_history_dream')) || [];
  }
  
  if (historyList[index]) {
    contentDiv.innerHTML = historyList[index].reading;
  }
};
'''
if "window.openHistoryReading" not in content:
    content += open_history_fn

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("SUCCESS")
