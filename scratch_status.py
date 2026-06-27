import os
import re

filepath = 'd:/tarot master/renderer.js'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update loadHistory to display the status badge
# For Tarot
old_tarot_header = '''<div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 10px; margin-bottom: 10px;">
            <span class="history-item-title">${item.title}</span>
            <span class="history-item-date" style="font-size: 11px;">${new Date(item.date).toLocaleString()}</span>
          </div>'''

new_tarot_header = '''<div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 10px; margin-bottom: 10px;">
            <span class="history-item-title">${item.title}</span>
            <div style="display: flex; align-items: center; gap: 10px;">
              <span style="font-size: 10px; padding: 3px 8px; border-radius: 10px; background: ${item.status === '⏳ Okunuyor...' ? 'rgba(255,165,0,0.2)' : 'rgba(0,255,0,0.1)'}; color: ${item.status === '⏳ Okunuyor...' ? 'orange' : '#7fff7f'};">${item.status || '✅ Okundu'}</span>
              <span class="history-item-date" style="font-size: 11px;">${new Date(item.date).toLocaleString()}</span>
            </div>
          </div>'''

content = content.replace(old_tarot_header, new_tarot_header)

# For Dream
old_dream_header = '''<div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 10px; margin-bottom: 10px;">
            <span class="history-item-title"><i class="fa-solid fa-wand-magic-sparkles"></i> Mistik Rüya Analizi</span>
            <span class="history-item-date" style="font-size: 11px;">${new Date(item.date).toLocaleString()}</span>
          </div>'''

new_dream_header = '''<div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 10px; margin-bottom: 10px;">
            <span class="history-item-title"><i class="fa-solid fa-wand-magic-sparkles"></i> Mistik Rüya Analizi</span>
            <div style="display: flex; align-items: center; gap: 10px;">
              <span style="font-size: 10px; padding: 3px 8px; border-radius: 10px; background: ${item.status === '⏳ Okunuyor...' ? 'rgba(255,165,0,0.2)' : 'rgba(0,255,0,0.1)'}; color: ${item.status === '⏳ Okunuyor...' ? 'orange' : '#7fff7f'};">${item.status || '✅ Okundu'}</span>
              <span class="history-item-date" style="font-size: 11px;">${new Date(item.date).toLocaleString()}</span>
            </div>
          </div>'''

content = content.replace(old_dream_header, new_dream_header)

# 2. Update revealAllCards to insert "Okunuyor" immediately and update later
old_reveal = '''async function revealAllCards() {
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

new_reveal = '''async function revealAllCards() {
  const max = wizardState.cardsCount;
  for (let i = 0; i < max; i++) {
    const cardInner = document.getElementById(`card-inner-${i}`);
    if (cardInner && !cardInner.classList.contains('flipped')) {
      flipCard(i);
    }
  }

  analyzeSynergies();
  saveToHistory(); 
  document.getElementById('reading-footer').style.display = 'none';

  // --- API ISTEGI VE POPUP ---
  const resultModal = document.getElementById('reading-result-modal');
  const spinner = document.getElementById('loading-spinner');
  const contentDiv = document.getElementById('llm-reading-content');
  const saveBtn = document.getElementById('btn-save-reading');
  
  resultModal.classList.add('active');
  spinner.style.display = 'block';
  contentDiv.style.display = 'none';
  if(saveBtn) saveBtn.style.display = 'none';

  const payload = {
    theme: wizardState.theme,
    question: wizardState.question.q,
    cards: currentDrawData.map(c => ({
      name: c.card.name,
      positionLabel: c.positionLabel,
      upright: c.upright
    }))
  };

  // 1. Profil Geçmişine "Okunuyor..." Olarak Ekle
  const readingId = Date.now().toString();
  let tHist = JSON.parse(localStorage.getItem('tarot_history_tarot')) || [];
  tHist.unshift({
    id: readingId,
    date: new Date().toISOString(),
    title: THEME_CONFIG[wizardState.theme]?.title || "Tarot Açılımı",
    question: wizardState.question?.q || "",
    cards: currentDrawData.map(c => ({
      id: c.card.id,
      name: c.card.name,
      upright: c.upright
    })),
    reading: "Yıldızlar hizalanıyor, evrenin mesajı alınıyor...",
    status: "⏳ Okunuyor..."
  });
  localStorage.setItem('tarot_history_tarot', JSON.stringify(tHist));
  // Eğer kullanıcı profil sayfasındaysa güncellensin (genelde okuma sayfasındadır ama olsun)
  if (typeof loadHistory === 'function') loadHistory();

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
      updateHistoryStatus('tarot_history_tarot', readingId, `<p style="color: var(--danger)">Hata: ${data.error}</p>`, "❌ Hata");
    } else {
      contentDiv.innerHTML = data.reading;
      // 2. İşlem tamamlanınca status'ü "Okundu" yap
      updateHistoryStatus('tarot_history_tarot', readingId, data.reading, "✅ Okundu");
    }
  } catch (error) {
    console.error("Backend error:", error);
    const errText = `<p style="color: var(--danger)">Sunucu bağlantısı kurulamadı. Lütfen API servisinin çalıştığından emin olun.</p>`;
    contentDiv.innerHTML = errText;
    updateHistoryStatus('tarot_history_tarot', readingId, errText, "❌ Hata");
  } finally {
    spinner.style.display = 'none';
    contentDiv.style.display = 'block';
  }
}'''

content = content.replace(old_reveal, new_reveal)

# 3. Update Dream Interpretation
old_dream = '''try {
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

new_dream = '''// 1. Profil Geçmişine "Okunuyor..." Olarak Ekle
    const readingId = Date.now().toString();
    let dHist = JSON.parse(localStorage.getItem('tarot_history_dream')) || [];
    dHist.unshift({
      id: readingId,
      date: new Date().toISOString(),
      dreamText: dreamText,
      reading: "Bilinçaltının sembolleri çözümleniyor...",
      status: "⏳ Okunuyor..."
    });
    localStorage.setItem('tarot_history_dream', JSON.stringify(dHist));
    if (typeof loadHistory === 'function') loadHistory();

    try {
      const response = await fetch('http://localhost:5000/api/dream/reading', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ dreamText: dreamText })
      });
      
      if (!response.ok) throw new Error(`HTTP Error: ${response.status}`);
      const data = await response.json();
      
      if (data.error) {
        const err = `<p style="color: var(--danger)">Hata: ${data.error}</p>`;
        contentDiv.innerHTML = err;
        updateHistoryStatus('tarot_history_dream', readingId, err, "❌ Hata");
      } else {
        contentDiv.innerHTML = data.reading;
        // 2. Başarılı olunca güncelle
        updateHistoryStatus('tarot_history_dream', readingId, data.reading, "✅ Okundu");
        dreamTextarea.value = ''; 
      }
    } catch (error) {
      const err = `<p style="color: var(--danger)">Sunucu bağlantısı kurulamadı. Lütfen API servisinin çalıştığından emin olun.</p>`;
      contentDiv.innerHTML = err;
      updateHistoryStatus('tarot_history_dream', readingId, err, "❌ Hata");
    } finally {
      spinner.style.display = 'none';
      contentDiv.style.display = 'block';
    }'''

content = content.replace(old_dream, new_dream)

# Add updateHistoryStatus function
update_fn = '''\n\nwindow.updateHistoryStatus = function(storageKey, id, readingText, status) {
  let hist = JSON.parse(localStorage.getItem(storageKey)) || [];
  const index = hist.findIndex(item => item.id === id);
  if (index !== -1) {
    hist[index].reading = readingText;
    hist[index].status = status;
    localStorage.setItem(storageKey, JSON.stringify(hist));
    if (typeof loadHistory === 'function') loadHistory();
  }
};
'''
if "window.updateHistoryStatus" not in content:
    content += update_fn

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("SUCCESS")
