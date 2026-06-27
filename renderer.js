// KOZMİK YILDIZ ARKA PLANI (CANVAS ENGINE)
const canvas = document.getElementById('stars-canvas');
const ctx = canvas.getContext('2d');

let stars = [];
const numStars = 100;

function resizeCanvas() {
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
  initStars();
}

class Star {
  constructor() {
    this.reset();
  }

  reset() {
    this.x = Math.random() * canvas.width;
    this.y = Math.random() * canvas.height;
    this.size = Math.random() * 1.5 + 0.2;
    this.speed = Math.random() * 0.05 + 0.01;
    this.alpha = Math.random();
    this.alphaSpeed = Math.random() * 0.01 + 0.005;
    this.color = Math.random() > 0.8 ? '#d4af37' : '#f0f0f5'; // Altın veya beyaz yıldızlar
  }

  update() {
    this.y -= this.speed;
    this.alpha += this.alphaSpeed;
    if (this.alpha > 1 || this.alpha < 0) {
      this.alphaSpeed = -this.alphaSpeed;
    }
    if (this.y < 0) {
      this.reset();
      this.y = canvas.height;
    }
  }

  draw() {
    ctx.shadowBlur = this.size * 3;
    ctx.shadowColor = this.color;
    ctx.fillStyle = this.color;
    ctx.globalAlpha = Math.max(0, Math.min(1, this.alpha));
    ctx.beginPath();
    ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
  }
}

function initStars() {
  stars = [];
  for (let i = 0; i < numStars; i++) {
    stars.push(new Star());
  }
}

function animateStars() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  stars.forEach(star => {
    star.update();
    star.draw();
  });
  requestAnimationFrame(animateStars);
}

window.addEventListener('resize', resizeCanvas);
resizeCanvas();
animateStars();


// TAROT TEMALARI VE YAPILANDIRMASI (THEME CONFIG)
const THEME_CONFIG = {
  love: {
    title: "Aşk & İlişkiler",
    questions: [
      { 
        id: "love_new", 
        text: "Yeni Aşk Arayışı / Yalnızlar İçin", 
        q: "Yeni biriyle ne zaman tanışacağım ve bu ilişki nasıl olacak?",
        slots: {
          3: ["Aşka dair gerçekte ne arıyorum?", "Kendime nasıl bir enerji çekiyorum?", "Potansiyel yeni ilişki nerede/nasıl karşıma çıkacak?"],
          5: ["Kalbim şu an aşka gerçekten hazır mı?", "İdeal partnerimin öne çıkan özelliği nedir?", "İkimizin bir araya gelmesini geciktiren engel ne?", "Onu hayatıma çekmek için ne yapmalıyım?", "Buluştuğumuzda ilişkinin ilk enerjisi nasıl olacak?"],
          7: ["Geçmiş aşk travmalarım ve derslerim", "Şu anki aşk enerjim", "Yakın gelecekteki fırsat/kişi", "Benim gizli beklentilerim", "Gelecek partnerin beklentileri", "Aramızdaki potansiyel sınav", "Nihai sonuç"],
          11: ["Aşka karşı mevcut durumum", "Aşka inancımı zorlayan engel", "Bilinçli olarak istediğim ilişki modeli", "Bilinçaltımdaki korkular", "Geçmiş ilişkilerden taşıdığım yük", "Yakın gelecekteki karşılaşma", "Benim dışarıdan görünen aynam", "Çevresel etkenler", "Sevilebilecek miyim korkusu/umudu", "Uzun vadeli ruh eşi potansiyeli", "Evrenin netleştirici tavsiyesi"]
        }
      },
      { 
        id: "love_current", 
        text: "Mevcut İlişki Dinamiği / Çiftler İçin", 
        q: "İlişkimizin gidişatı nedir, partnerimin bana karşı gerçek hisleri neler?",
        slots: {
          3: ["Benim ilişkiye kattıklarım", "Partnerimin ilişkiye kattıkları", "İlişkimizin ortak geleceği"],
          5: ["Aramızdaki temel bağ/iletişim", "Partnerimin benden gizlediği", "Benim ondan gerçek beklentim", "Çözülmesi gereken ilk sorun", "İlişkinin gideceği yön"],
          7: ["İlişkinin geçmiş temeli", "Şu anki duygusal durumumuz", "Yakın gelecekteki gelişme", "Benim ilişkideki rolüm/tutumum", "Partnerimin ilişkideki rolü/tutumu", "Aramızdaki gizli çatışma / Dış müdahale", "İlişkimizin nihai potansiyeli"],
          11: ["İlişkinin kalbi / Mevcut merkez", "Aramızdaki en büyük zorluk/engel", "Ortak bilinçli hedeflerimiz", "Bilinçaltındaki gizli hisler", "Geçmişte yaşanan ve aşılması gereken konu", "Yakın gelecekte bizi bekleyen değişim", "Benim sınırlarım ve duruşum", "Aile/Arkadaş gibi çevresel etkiler", "Kaybetme korkusu / Evlilik umudu", "Uzun vadeli beraberlik sonucu", "İlişkiyi iyileştirecek anahtar eylem"]
        }
      },
      { 
        id: "love_ex", 
        text: "Eski Sevgili / Geri Dönüş", 
        q: "Eski sevgilim geri dönecek mi, aramızdaki bağ tamamen koptu mu?",
        slots: {
          3: ["Ayrılığın gerçek sebebi", "O şu an ne hissediyor?", "Yeniden birleşme ihtimali"],
          5: ["Benim şu anki hislerim", "Onun şu anki hisleri", "Onu geri getirebilecek etken", "Uzak durmamı gerektiren sebep", "Aramızdaki bağın geleceği"],
          7: ["İlişkiyi bitiren temel geçmiş sorun", "Eski partnerimin şu anki durumu/düşüncesi", "Yeniden iletişim kurulacak mı?", "Benim bu duruma karşı duruşum", "Onun hayatındaki dış etkiler", "Çözülmesi gereken en büyük sorun", "Bu bağın nihai sonucu"],
          11: ["Aramızdaki mevcut enerjisel bağ", "Bizi ayrı tutan temel neden", "Benim barışmak için bilinçli isteğim", "Onun bilinçaltındaki pişmanlıkları", "Ayrılığa sebep olan geçmiş kökler", "Yakın gelecekteki eylem/iletişim", "Benim hatalarım ve çıkarmam gereken ders", "Çevrenin etkisi", "Tamamen kopma korkusu / Yeniden başlama umudu", "Uzun vadeli kaderimiz", "Tamamen bırakmalı mıyım yoksa beklemeli miyim?"]
        }
      }
    ]
  },
  career: {
    title: "Kariyer & İş",
    questions: [
      { 
        id: "career_search", 
        text: "İş Arama ve Değişiklik", 
        q: "Ne zaman yeni bir iş bulacağım ve bu kariyer değişimi benim için uygun mu?",
        slots: {
          3: ["İş arayışındaki gerçek beklentim", "Karşıma çıkacak fırsat", "Kariyerimin yeni yönü"],
          5: ["Geçmiş iş deneyimlerinden aldığım ders", "Şu anki yeteneklerim ve potansiyelim", "Yeni işi bulmamı engelleyen blokaj", "Evrenin iş bulma tavsiyesi", "Yeni işin bana katacağı değer"],
          7: ["Kariyer geçmişim", "Şimdiki zihniyetim", "Yakın gelecekteki fırsat", "Benim çabam", "Mülakatlar/Çevre etkisi", "Beklenmedik zorluk", "Yeni iş pozisyonu"],
          11: ["Mevcut işsizlik/arama durumu", "İş bulma sürecindeki temel engel", "Bilinçli kariyer hedefim", "Bilinçaltındaki başarısızlık korkum", "Eski işten taşıdığım yük", "Yakın zamanda atılacak adım", "Kendi değerimi ne kadar biliyorum?", "Piyasa koşulları ve diğer adaylar", "İşsizlik endişesi / Yeni başlangıç umudu", "Uzun vadeli kariyer sonucu", "Başarı için kilit tavsiye"]
        }
      },
      { 
        id: "career_promo", 
        text: "Terfi, Zam ve Yükselme", 
        q: "Mevcut işimde hak ettiğim terfiyi veya zammı alacak mıyım?",
        slots: {
          3: ["Mevcut işteki konumum", "Yöneticilerimin bana bakış açısı", "Terfi/Zam ihtimali"],
          5: ["Geçmişteki emeklerim", "Beni haklı çıkaran en büyük gücüm", "Yükselişimin önündeki engel", "Taleplerimi nasıl iletmeliyim?", "Nihai kariyer ilerlemesi"],
          7: ["İşe başladığımdan beri gösterdiğim çaba", "Şu anki mesleki tatminim", "Yakın gelecekteki performans değerlendirmesi", "Benim yaklaşımım", "Yöneticiler ve rakipler", "Gözden kaçırdığım eksikliğim", "Terfi ve zam sonucu"],
          11: ["Şu anki mesleki değerim", "Yükselmeme engel olan faktör", "Hak ettiğime olan inancım", "Yetersizlik korkum veya sabırsızlığım", "Geçmiş başarılarım", "Yakın zamanda yapacağım hamle", "Gücüm ve yeteneklerim", "Şirket içi dinamikler ve yöneticiler", "Hakkımın yenmesi korkusu / Terfi umudu", "Uzun vadede işte gelinecek nokta", "Yükselmek için atılması gereken adım"]
        }
      },
      { 
        id: "career_conflict", 
        text: "İş Yeri Huzuru ve İletişim", 
        q: "İş arkadaşlarım ve yöneticilerimle olan ilişkilerimi nasıl düzeltebilirim?",
        slots: {
          3: ["İş yerindeki mevcut hava", "Gerginliğin asıl sebebi", "Huzuru sağlamanın yolu"],
          5: ["Benim iş ortamındaki duruşum", "Sorun yaşadığım kişinin niyeti", "Aramızdaki iletişim kopukluğu", "Atmam gereken uzlaşma adımı", "İş yeri huzurunun geleceği"],
          7: ["Sorunun geçmişteki kaynağı", "Şu anki psikolojik durumum", "Yakın gelecekteki tartışma potansiyeli", "Benim hatam veya savunmam", "Karşı tarafın destekçileri/Çevresel baskı", "Aşılması gereken ego/inat", "Nihai anlaşma veya ayrılık"],
          11: ["Mevcut iş yeri çatışması", "Gerçekte anlaşılamayan nokta", "Huzur için bilinçli isteğim", "Bilinçaltındaki rekabet duygum", "Geçmişte biriken öfkeler", "Yakın zamanda yapılacak yüzleşme", "Benim profesyonelliğim", "Diğer iş arkadaşlarının tavrı", "Kovulma/İstifa korkusu / Uyum umudu", "Uzun vadeli iş ilişkisi", "Sorunu çözecek altın tavsiye"]
        }
      }
    ]
  },
  finance: {
    title: "Finans & Para",
    questions: [
      { 
        id: "finance_flow", 
        text: "Finansal Bereket ve Gidişat", 
        q: "Maddi durumum önümüzdeki dönemde nasıl gelişecek?",
        slots: {
          3: ["Mevcut maddi gücüm", "Para akışını etkileyen faktör", "Gelecekteki finansal durumum"],
          5: ["Geçmişteki harcama alışkanlıklarım", "Şu anki kazanç/para ilişkim", "Bereketimi tıkayan enerji", "Nasıl tasarruf/gelir elde edebilirim?", "Gelecekteki refah seviyem"],
          7: ["Maddi temel ve birikimler", "Mevcut ekonomik kaygılarım", "Yakın gelecekteki gelir fırsatı", "Kişisel para yönetimim", "Dışsal ekonomik krizler", "Beklenmedik masraf veya borç", "Nihai finansal güvenlik"],
          11: ["Şu anki banka/cüzdan durumum", "Bereketi kesen en büyük engel", "Zenginliğe dair bilinçli arzum", "Bilinçaltındaki fakirlik korkum", "Aileden gelen para inancı", "Yakın gelecekteki para girişi", "Benim çalışma kapasitem", "Genel ekonomi ve dış destek", "İflas korkusu / Zenginlik umudu", "Uzun vadeli birikim ve zenginlik", "Parayı çekmek için tavsiye"]
        }
      },
      { 
        id: "finance_invest", 
        text: "Yatırımlar ve Yeni Girişimler", 
        q: "Yeni bir iş kurmak veya yatırım yapmak için doğru zaman mı?",
        slots: {
          3: ["Yatırım planının potansiyeli", "Gözden kaçan gizli risk", "Yatırımın nihai getirisi"],
          5: ["Bu fikrin temeli", "Mevcut kaynaklarım", "Karşılaşacağım ilk zorluk", "Doğru hamle ne olmalı?", "Girişimin sonucu"],
          7: ["Geçmiş ticari tecrübelerim", "Şu anki kararlılığım", "Yakın gelecekteki piyasa durumu", "Benim liderlik/iş gücüm", "Rakipler ve piyasa", "Öngörülemeyen kayıp ihtimali", "Başarı veya başarısızlık"],
          11: ["Mevcut girişim fikri", "Yatırımın önündeki risk", "Kazanma ve büyüme hedefi", "Zarar etme korkusu", "Geçmişte kaçırılan fırsatlar", "Yakın zamandaki ticari hamle", "Benim iş zekam", "Piyasa koşulları ve yatırımcılar", "Sermayeyi kaybetme korkusu / Kazanç umudu", "Girişimin uzun vadeli kârı", "Evrenin yatırım tavsiyesi"]
        }
      },
      { 
        id: "finance_debt", 
        text: "Borçlar ve Finansal Sıkışıklık", 
        q: "Maddi yüklerimden kurtulmak için hangi adımları atmalıyım?",
        slots: {
          3: ["Borçların temel sebebi", "Borcu kapatmak için mevcut kaynak", "Finansal ferahlama ne zaman?"],
          5: ["Maddi sıkıntının psikolojik kökeni", "Şu anki durumun ağırlığı", "Gözden kaçan ek gelir kapısı", "Alınması gereken acil önlem", "Borçsuz hayata geçiş süreci"],
          7: ["Geçmişteki hesapsız adımlar", "Şu anki kısıtlamalarım", "Yakın gelecekteki ödeme/gelir", "Tasarruf iradem", "Bankalar/Alacaklılar", "Aşılması gereken borç baskısı", "Finansal bağımsızlık"],
          11: ["Borç batağındaki güncel durum", "Sıkışıklığı artıran ana sebep", "Kurtulma konusundaki kararlılığım", "Tükenmişlik ve stres", "Geçmişten gelen finansal alışkanlık", "Yakın zamandaki gelir planı", "Kendi çabam", "Kredi/Banka/Dış Destek", "Haciz/İflas korkusu / Özgürlük umudu", "Tamamen borçsuzluk", "Çıkış yolu için net tavsiye"]
        }
      }
    ]
  },
  growth: {
    title: "Kişisel Gelişim",
    questions: [
      { 
        id: "growth_block", 
        text: "Bilinçaltı Blokajlar", 
        q: "Hayatımda ilerlememi engelleyen içsel korkum veya kalıbım nedir?",
        slots: {
          3: ["Beni geride tutan duygu", "Bu blokajın kökeni", "Özgürleşme yolu"],
          5: ["Çocukluktan/Geçmişten gelen yara", "Şu an bana verdiği zarar", "Bilinçaltımın benden gizlediği", "Kabul etmem gereken gerçek", "Şifalanma sonucu"],
          7: ["Blokajın oluştuğu geçmiş olay", "Şu anki kısır döngüm", "Yakın gelecekteki uyanış fırsatı", "Benim içsel gücüm", "Çevrenin bu yarayı nasıl tetiklediği", "Yüzleşmem gereken en acı gerçek", "İçsel huzur ve özgürlük"],
          11: ["Mevcut ruhsal durum", "Beni durduran ana korku", "Özgürleşme isteğim", "Bilinçaltının konfor alanı", "Geçmişin karanlık travması", "Yakında yaşanacak aydınlanma", "Kendime olan sevgim/saygım", "Başkalarının üzerimdeki etkisi", "Değişim korkusu / Gelişim umudu", "Tamamen iyileşme durumu", "Blokajı kırmak için ruhsal eylem"]
        }
      },
      { 
        id: "growth_purpose", 
        text: "Ruhsal Yaşam Amacı", 
        q: "Bu yaşamda öğrenmem ve odaklanmam gereken ruhsal ders nedir?",
        slots: {
          3: ["En güçlü ruhsal yeteneğim", "Aşmam gereken ego", "Evrensel amacım"],
          5: ["Geçmiş yaşamlardan gelen ders", "Şu anki ruhsal farkındalığım", "Evrenin beni yönlendirdiği yol", "Geliştirmem gereken özelliğim", "Ruhsal tatmin ve bütünlük"],
          7: ["Karmik geçmişim", "Şu anki uyanış sürecim", "Yakın gelecekteki ruhsal görev", "Benim aydınlık potansiyelim", "İlahi rehberler ve dış yardım", "Ego sınavlarım", "Nihai ruhsal aydınlanma"],
          11: ["Şu anki hayatımın anlamı", "Yolumu kaybettiren yanılgı", "Bilinçli varoluş hedefim", "Ruhumun derin arzusu", "Geçmişin karmik yükleri", "Yakın zamanda açılacak yeni kapı", "Kendi iç sesim (Yüksek Benlik)", "Dünyanın bana sunduğu roller", "Anlamsızlık korkusu / İlahi bütünlük umudu", "Hayat amacımın zirvesi", "Ruhsal amacımı yaşamak için tavsiye"]
        }
      },
      { 
        id: "growth_daily", 
        text: "Günlük Mistik Tavsiye", 
        q: "Bugün evrenin bana vermek istediği temel mesaj veya uyarı nedir?",
        slots: {
          3: ["Bugünün ana enerjisi", "Dikkat etmem/Uzak durmam gereken", "Bugünün ruhsal hediyesi"],
          5: ["Bugünün odak noktası", "Karşılaşabileceğim küçük bir zorluk", "Kullanmam gereken gücüm", "Günün tavsiyesi", "Günün nihai sonucu"],
          7: ["Dünden gelen enerji", "Şu anki sabah enerjisi", "Öğle saatlerindeki değişim", "Benim gün içindeki ruh halim", "Çevremdeki insanların enerjisi", "Gizli bir uyarı", "Günün akşam saatleri ve huzur"],
          11: ["Günün genel teması", "Gün içindeki engel", "Hedeflediğim şey", "İçimdeki huzursuzluk", "Dünden taşıdığım yük", "Yakın saatlerdeki olay", "Benim enerjim", "Etrafımdaki dünya", "Günün getireceği korku/umut", "Günün toplam özeti", "Günü kurtaracak tavsiye"]
        }
      }
    ]
  },
  decisions: {
    title: "Karar & Seçimler",
    questions: [
      { 
        id: "decisions_cross", 
        text: "İki Seçenek (Yol Ayrımı)", 
        q: "A seçeneğini mi yoksa B seçeneğini mi seçmeliyim? Hangisi benim için daha hayırlı?",
        slots: {
          3: ["A seçeneğinin potansiyeli", "B seçeneğinin potansiyeli", "Karar tavsiyesi"],
          5: ["Kararsızlığın kök nedeni", "A seçeneğinin olumlu/olumsuz yanı", "B seçeneğinin olumlu/olumsuz yanı", "Kalbin gizli arzusu", "En hayırlı karar"],
          7: ["Kararın ortaya çıkış sebebi", "Mevcut kafa karışıklığı", "A'nın getireceği gelecek", "B'nin getireceği gelecek", "Dış faktörlerin baskısı", "Gözden kaçırılan risk", "Net karar sonucu"],
          11: ["Kararsızlığın tam ortası", "Seçim yapmayı zorlaştıran unsur", "Mantığımın dediği (A)", "Duygularımın dediği (B)", "Kararın geçmişi", "İlk adımı atınca olacaklar", "Kendi iradem", "Başkalarının beklentileri", "Yanlış karar verme korkusu", "Kararın uzun vadeli etkisi", "Karar kilidini açacak tavsiye"]
        }
      },
      { 
        id: "decisions_action", 
        text: "Eyleme Geçiş ve Sırlar", 
        q: "Bu kararı alırken gözden kaçırdığım gizli faktör nedir?",
        slots: {
          3: ["Karardaki asıl gerçeğim", "Benden gizlenen sır", "Eylem zamanı ve şekli"],
          5: ["Kararın görünen yüzü", "Görünmeyen gizli risk", "Benim kendi kör noktam", "Tavsiye edilen eylem", "Sonuçların bana etkisi"],
          7: ["Kararı destekleyen geçmiş tecrübe", "Şu anki gerçek durum", "Yakın gelecekteki ortaya çıkacak sır", "Benim olaylara bakış açım", "Sırrı saklayan çevre", "Büyük yanılgı/Tuzak", "Gerçek aydınlanma"],
          11: ["Kararın yüzeydeki durumu", "Ortaya çıkmayan engel", "Benim planım", "Gizli endişem", "Geçmişten saklananlar", "Eyleme geçildiğinde patlayacak konu", "Kendi yeteneğim/gücüm", "Çevrenin gerçek yüzü", "Aldanma korkusu / Netlik umudu", "Tüm sırlar açığa çıkınca durum", "Evrenin en dürüst uyarısı"]
        }
      }
    ]
  },
  social: {
    title: "Aile & Sosyal",
    questions: [
      { 
        id: "social_family", 
        text: "Aile İçi Çatışmalar", 
        q: "Ailemle yaşadığım anlaşmazlığı çözmek için nasıl bir yaklaşım sergilemeliyim?",
        slots: {
          3: ["Çatışmanın kök nedeni", "Ailemin bana bakış açısı", "Huzuru sağlamanın yolu"],
          5: ["Geçmiş aile travması", "Şu anki kırgınlıklar", "Yanlış anlaşılan konu", "Nasıl davranmalıyım?", "Ailenin gelecekteki uyumu"],
          7: ["Kök aile bağları", "Mevcut gerginlik", "Yakın gelecekteki görüşme", "Benim ailedeki rolüm", "Diğer aile üyelerinin etkisi", "Ortadaki büyük inat/ego", "Barışma ve sevgi"],
          11: ["Mevcut aile kavgası", "İletişimi koparan engel", "Barış için bilinçli istek", "Bilinçaltındaki kırgınlık", "Çocukluktan gelen sorun", "Yakın zamanda atılacak adım", "Benim empatim/sınırlarım", "Ailenin gelenekleri/beklentileri", "Reddedilme korkusu / Sevgi umudu", "Uzun vadeli aile bağı", "Şifalanma için tavsiye"]
        }
      },
      { 
        id: "social_friends", 
        text: "Arkadaşlık Bağları ve Sadakat", 
        q: "Çevremdeki arkadaşlarımdan hangileri bana gerçekten destek oluyor, hangileri zarar veriyor?",
        slots: {
          3: ["Sosyal çevremdeki enerjim", "Sahte veya gizli düşman", "Gerçek ve sadık dost"],
          5: ["Arkadaşlıklara bakış açım", "Beni kıskanan/aşağı çeken enerji", "Beni destekleyen/yücelten enerji", "Sınır çizmem gereken durum", "Arkadaşlık ilişkilerimin sonucu"],
          7: ["Geçmişteki ihanetler/dostluklar", "Şu anki sosyal ortamım", "Yakın gelecekteki sırların ifşası", "Benim arkadaşlara verdiğim değer", "Çevremdeki insanların gerçek yüzü", "Arkadan dönen dedikodu/işler", "Sağlam ve kalıcı dostlar"],
          11: ["Mevcut sosyal hayat", "Sosyal ilişkilere engel olan güvensizlik", "Popüler/Sevilen biri olma isteği", "Dışlanma korkusu", "Geçmişte yaşanan büyük bir olay", "Yakın zamanda gerçekleşecek davet/olay", "Kendi dürüstlüğüm", "Ortak arkadaş grubunun etkisi", "Yalnızlık korkusu / Bağlılık umudu", "Uzun vadede yanımda kalacaklar", "Dostlukları ayıklama tavsiyesi"]
        }
      }
    ]
  }
};

// ASTROLOJİ VE ELEMENT BİLGİSİ
const SUIT_ASTROLOGY = {
  cups: "🌊 Element: Su (Yengeç, Akrep, Balık) | Temalar: Sezgi, Duygular, İlişkiler",
  wands: "🔥 Element: Ateş (Koç, Aslan, Yay) | Temalar: Tutku, Enerji, Eylem, Kariyer",
  swords: "💨 Element: Hava (İkizler, Terazi, Kova) | Temalar: Zihin, Mantık, Çatışmalar, İletişim",
  pentacles: "🌱 Element: Toprak (Boğa, Başak, Oğlak) | Temalar: Maddiyat, İş, Para, Güvenlik",
  major: "✨ Element: Kozmik (Ruhsal Dönüşümler) | Temalar: Yaşam Dersleri, Kader, Büyük Döngüler"
};

// UYGULAMA DURUMU (STATE)
let cardDatabase = {};
let wizardState = {
  step: 'theme',
  theme: null,
  question: null,
  cardsCount: null
};

let selectedCards = []; // Yelpazeden tıklanan kartların indeksleri
let currentDrawData = []; // Çekilen kart nesneleri
let remainingDeck = []; // Kalan kartların kodları (Netleştirici çekmek için)
let isShuffled = false;
let isAutoDrawing = false;

// ELEMENT BAĞLANTILARI
const loginScreen = document.getElementById('login-screen');
const welcomeScreen = document.getElementById('welcome-screen');
const astrologyScreen = document.getElementById('astrology-screen');
const dreamScreen = document.getElementById('dream-screen');
const readingScreen = document.getElementById('reading-screen');
const libraryScreen = document.getElementById('library-screen');
const historyScreen = document.getElementById('history-screen');

const navHome = document.getElementById('nav-home');
const navAstrology = document.getElementById('nav-astrology');
const navDream = document.getElementById('nav-dream');
const navLibrary = document.getElementById('nav-library');
const navHistory = document.getElementById('nav-history');

let authToken = localStorage.getItem('tarot_auth_token');

// VERİ YÜKLEME
async function loadDatabase() {
  try {
    const response = await fetch('cards.json');
    cardDatabase = await response.json();
    console.log('Veri tabanı yüklendi. Toplam kart:', Object.keys(cardDatabase).length);
    setupLibrary();
  } catch (error) {
    console.error('Veri tabanı yüklenirken hata oluştu:', error);
  }
}

document.addEventListener('DOMContentLoaded', () => {
  loadDatabase();
  setupEventListeners();
  loadHistory();
  
  // Giriş yapılmışsa doğrudan ana ekrana geç, değilse login ekranında kal
  if (authToken) {
    showScreen(welcomeScreen);
    initWizard();
  } else {
    showScreen(loginScreen);
  }
});

// GLOBAL PROFILE FUNCTIONS
function calculateZodiacAndAge(dateString) {
  const profileZodiac = document.getElementById('profile-zodiac');
  const profileAge = document.getElementById('profile-age');
  if (!profileZodiac || !profileAge) return;

  if (!dateString) {
    profileZodiac.textContent = "-";
    profileAge.textContent = "-";
    return;
  }
  const birthDate = new Date(dateString);
  const today = new Date();
  
  let age = today.getFullYear() - birthDate.getFullYear();
  const m = today.getMonth() - birthDate.getMonth();
  if (m < 0 || (m === 0 && today.getDate() < birthDate.getDate())) {
    age--;
  }
  profileAge.textContent = age > 0 ? age : "-";

  const day = birthDate.getDate();
  const month = birthDate.getMonth() + 1;
  let zodiac = "-";

  if ((month === 3 && day >= 21) || (month === 4 && day <= 19)) zodiac = "Koç";
  else if ((month === 4 && day >= 20) || (month === 5 && day <= 20)) zodiac = "Boğa";
  else if ((month === 5 && day >= 21) || (month === 6 && day <= 20)) zodiac = "İkizler";
  else if ((month === 6 && day >= 21) || (month === 7 && day <= 22)) zodiac = "Yengeç";
  else if ((month === 7 && day >= 23) || (month === 8 && day <= 22)) zodiac = "Aslan";
  else if ((month === 8 && day >= 23) || (month === 9 && day <= 22)) zodiac = "Başak";
  else if ((month === 9 && day >= 23) || (month === 10 && day <= 22)) zodiac = "Terazi";
  else if ((month === 10 && day >= 23) || (month === 11 && day <= 21)) zodiac = "Akrep";
  else if ((month === 11 && day >= 22) || (month === 12 && day <= 21)) zodiac = "Yay";
  else if ((month === 12 && day >= 22) || (month === 1 && day <= 19)) zodiac = "Oğlak";
  else if ((month === 1 && day >= 20) || (month === 2 && day <= 18)) zodiac = "Kova";
  else if ((month === 2 && day >= 19) || (month === 3 && day <= 20)) zodiac = "Balık";
  
  profileZodiac.textContent = zodiac;
}

function loadProfileData() {
  const username = localStorage.getItem('tarot_profile_username') || '';
  const fullname = localStorage.getItem('tarot_profile_fullname') || '';
  const dob = localStorage.getItem('tarot_profile_dob') || '';
  const email = localStorage.getItem('tarot_user_email') || '';

  const elUsername = document.getElementById('profile-username');
  const elFullname = document.getElementById('profile-fullname');
  const elDob = document.getElementById('profile-dob');
  const elEmail = document.getElementById('profile-email');

  if(elUsername) elUsername.value = username;
  if(elFullname) elFullname.value = fullname;
  if(elDob) elDob.value = dob;
  if(elEmail) elEmail.value = email;

  if (dob) {
    calculateZodiacAndAge(dob);
  }
}

// EKRAN YÖNETİMİ
function showScreen(screen) {
  const screens = [loginScreen, welcomeScreen, astrologyScreen, dreamScreen, readingScreen, libraryScreen, historyScreen];
  screens.forEach(s => s.classList.remove('active'));
  screen.classList.add('active');

  // Navigasyon butonları aktiflik durumu
  const navBtns = [navHome, navAstrology, navDream, navLibrary, navHistory];
  navBtns.forEach(btn => btn.classList.remove('active'));

  if (screen === welcomeScreen || screen === readingScreen) navHome.classList.add('active');
  else if (screen === astrologyScreen) navAstrology.classList.add('active');
  else if (screen === dreamScreen) navDream.classList.add('active');
  else if (screen === libraryScreen) navLibrary.classList.add('active');
  else if (screen === historyScreen) navHistory.classList.add('active');
}


// SİHİRBAZ MANTIĞI (WIZARD ENGINE)
function initWizard() {
  goToWizardStep('theme');
  wizardState = { step: 'theme', theme: null, question: null, cardsCount: null };
  
  // Tema Kartları Clicks
  const themeCards = document.querySelectorAll('.theme-card');
  themeCards.forEach(card => {
    card.classList.remove('selected');
    card.addEventListener('click', () => {
      themeCards.forEach(c => c.classList.remove('selected'));
      card.classList.add('selected');
      wizardState.theme = card.getAttribute('data-theme');
      
      // Soru listesini oluştur
      setupQuestionsForTheme(wizardState.theme);
      goToWizardStep('question');
    });
  });

  // Seviye Kartları Clicks
  const levelCards = document.querySelectorAll('.level-card');
  levelCards.forEach(card => {
    card.classList.remove('selected');
    card.addEventListener('click', () => {
      levelCards.forEach(c => c.classList.remove('selected'));
      card.classList.add('selected');
      wizardState.cardsCount = parseInt(card.getAttribute('data-cards'), 10);
      document.getElementById('btn-start-reading').style.display = 'inline-flex';
    });
  });

  // Modal kapama
  document.getElementById('btn-close-result-modal').addEventListener('click', () => {
    document.getElementById('reading-result-modal').classList.remove('active');
  });

  document.getElementById('btn-save-reading').addEventListener('click', () => {
    // Burada günlüğe kaydetme işlemi yapılacak
    alert("Okuma başarıyla günlüğe kaydedildi!");
    document.getElementById('reading-result-modal').classList.remove('active');
    
    // Geçmişe ekle
    const historyEntry = {
      id: Date.now(),
      theme: wizardState.theme,
      question: getFinalQuestion(),
      cardsCount: wizardState.cardsCount,
      date: new Date().toISOString(),
      reading: document.getElementById('llm-reading-content').innerHTML
    };
    
    // DB'ye kaydetme yerine şimdilik local storage
    let history = JSON.parse(localStorage.getItem('tarot_history') || '[]');
    history.push(historyEntry);
    localStorage.setItem('tarot_history', JSON.stringify(history));
    
    // Ana ekrana dön
    showScreen(welcomeScreen);
    initWizard();
  });
}

function goToWizardStep(stepId) {
  wizardState.step = stepId;
  const steps = ['theme', 'question', 'level'];
  steps.forEach(s => {
    document.getElementById(`step-${s}`).classList.remove('active');
  });
  document.getElementById(`step-${stepId}`).classList.add('active');
}

function setupQuestionsForTheme(themeKey) {
  const questionList = document.getElementById('wizard-question-list');
  questionList.innerHTML = '';
  
  const themeInfo = THEME_CONFIG[themeKey];
  if (!themeInfo) return;

  themeInfo.questions.forEach((qObj, index) => {
    const item = document.createElement('div');
    item.className = 'question-item';
    item.dataset.qId = qObj.id;
    item.dataset.qText = qObj.q;
    
    item.innerHTML = `
      <div class="question-item-radio"></div>
      <div>
        <strong>${qObj.text}</strong>
        <p style="font-size: 11px; margin-top: 3px; font-style: italic;">"${qObj.q}"</p>
      </div>
    `;

    item.addEventListener('click', () => {
      document.querySelectorAll('.question-item').forEach(qi => qi.classList.remove('selected'));
      item.classList.add('selected');
      wizardState.question = qObj;
      
      // Kısa gecikmeyle sonraki adıma geç
      setTimeout(() => {
        goToWizardStep('level');
      }, 400);
    });

    questionList.appendChild(item);
  });
}

// Global olarak tetiklenebilmesi için event listener eklemesini yapalım.
// Bu listener document yüklenince veya setupReadingScreen içinde çağrılabilir.
document.addEventListener('DOMContentLoaded', () => {
  document.getElementById('btn-reveal-all').addEventListener('click', revealAllCards);
});

function setupEventListeners() {
  // --- LOGIN EKRANI ---
  document.getElementById('btn-login-google').addEventListener('click', () => {
    // Şimdilik sahte token oluşturup geçiş yapıyoruz
    localStorage.setItem('tarot_auth_token', 'mock_jwt_token_google');
    localStorage.setItem('tarot_user_email', 'kullanici@gmail.com');
    authToken = 'mock_jwt_token_google';
    document.getElementById('profile-email').value = 'kullanici@gmail.com';
    showScreen(welcomeScreen);
    initWizard();
  });

  document.getElementById('btn-login-guest').addEventListener('click', () => {
    localStorage.setItem('tarot_auth_token', 'mock_jwt_token_guest');
    localStorage.setItem('tarot_user_email', 'Misafir Kullanıcı');
    authToken = 'mock_jwt_token_guest';
    document.getElementById('profile-email').value = 'Misafir Kullanıcı';
    showScreen(welcomeScreen);
    initWizard();
  });

  // --- NAVIGATION ---
  navHome.addEventListener('click', () => {
    if(!authToken) return showScreen(loginScreen);
    showScreen(welcomeScreen);
    initWizard();
  });
  navAstrology.addEventListener('click', () => {
    if(!authToken) return showScreen(loginScreen);
    showScreen(astrologyScreen);
  });
  navDream.addEventListener('click', () => {
    if(!authToken) return showScreen(loginScreen);
    showScreen(dreamScreen);
  });
  navLibrary.addEventListener('click', () => {
    if(!authToken) return showScreen(loginScreen);
    showScreen(libraryScreen);
    setupLibrary();
  });
  navHistory.addEventListener('click', () => {
    if(!authToken) return showScreen(loginScreen);
    showScreen(historyScreen);
    loadHistory();
  });

  // Sihirbaz geri butonları
  document.getElementById('btn-prev-to-theme').addEventListener('click', () => {
    goToWizardStep('theme');
  });
  document.getElementById('btn-prev-to-question').addEventListener('click', () => {
    goToWizardStep('question');
  });

  // Açılımı Başlat Butonu
  document.getElementById('btn-start-reading').addEventListener('click', () => {
    startReadingFlow();
  });

  document.getElementById('btn-back-to-home').addEventListener('click', () => {
    showScreen(welcomeScreen);
    initWizard();
  });
  
  // Karıştırma
  document.getElementById('btn-shuffle').addEventListener('click', shuffleDeck);
  
  // Otomatik Seç
  document.getElementById('btn-auto-draw').addEventListener('click', startAutoDraw);
  
  // Hepsini Aç
  document.getElementById('btn-reveal-all').addEventListener('click', revealAllCards);

  // Tarot Yorumunu Kaydet
  const btnSaveReading = document.getElementById('btn-save-reading');
  if (btnSaveReading) {
    btnSaveReading.addEventListener('click', () => {
      const contentDiv = document.getElementById('llm-reading-content');
      let tHist = JSON.parse(localStorage.getItem('tarot_history_tarot')) || [];
      tHist.unshift({
        date: new Date().toISOString(),
        title: THEME_CONFIG[wizardState.theme]?.title || "Tarot Açılımı",
        question: getFinalQuestion(),
        cards: currentDrawData.map(c => ({
          id: c.code,
          name: c.name,
          upright: c.upright
        })),
        reading: contentDiv.innerHTML,
        status: "✅ Kaydedildi"
      });
      localStorage.setItem('tarot_history_tarot', JSON.stringify(tHist));
      alert("Açılımınız Kozmik Profilinize başarıyla kaydedildi!");
      document.getElementById('reading-result-modal').classList.remove('active');
      if (typeof loadHistory === 'function') loadHistory();
    });
  }

  // Modal kapatma
  document.getElementById('btn-close-modal').addEventListener('click', closeModal);
  document.getElementById('detail-modal').addEventListener('click', (e) => {
    if (e.target === document.getElementById('detail-modal')) closeModal();
  });

  // Modal Tab Değişimi
  const tabBtns = document.querySelectorAll('.tab-btn');
  tabBtns.forEach(btn => {
    btn.addEventListener('click', (e) => {
      const targetTab = e.target.getAttribute('data-tab');
      switchTab(targetTab);
    });
  });

  // Kütüphane Arama ve Filtreler
  document.getElementById('library-search').addEventListener('input', filterLibrary);
  const filterBtns = document.querySelectorAll('.btn-filter');
  filterBtns.forEach(btn => {
    btn.addEventListener('click', (e) => {
      filterBtns.forEach(b => b.classList.remove('active'));
      e.target.classList.add('active');
      filterLibrary();
    });
  });

  // Geçmişi Temizle
  document.getElementById('btn-clear-history').addEventListener('click', clearHistory);

  // --- ASTROLOJİ ETKİLEŞİMLERİ ---
  const zodiacCards = document.querySelectorAll('.zodiac-card');
  const astrologyGrid = document.getElementById('zodiac-grid');
  const astrologyResult = document.getElementById('astrology-result-area');
  const zodiacTitle = document.getElementById('selected-zodiac-title');
  const btnAstroBack = document.getElementById('btn-astro-back');

  zodiacCards.forEach(card => {
    card.addEventListener('click', async () => {
      const signName = card.querySelector('span').textContent;
      zodiacTitle.textContent = `${signName} Burcu Yorumu`;
      astrologyGrid.style.display = 'none';
      astrologyResult.style.display = 'block';
      
      const dailyEl = document.getElementById('astro-daily-content');
      const weeklyEl = document.getElementById('astro-weekly-content');
      const monthlyEl = document.getElementById('astro-monthly-content');
      
      dailyEl.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Yıldızlar hizalanıyor...`;
      weeklyEl.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Gökyüzü inceleniyor...`;
      monthlyEl.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Gezegenler analiz ediliyor...`;
      
      try {
        const response = await fetch('http://localhost:5000/api/astrology/reading', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({ sign: signName })
        });
        
        if (!response.ok) throw new Error(`HTTP Error: ${response.status}`);
        
        const data = await response.json();
        
        if (data.error) {
          const errMsg = `<span style="color: var(--danger)">Yıldız haritası alınamadı: ${data.error}</span>`;
          dailyEl.innerHTML = errMsg;
          weeklyEl.innerHTML = errMsg;
          monthlyEl.innerHTML = errMsg;
        } else {
          dailyEl.textContent = data.daily;
          weeklyEl.textContent = data.weekly;
          monthlyEl.textContent = data.monthly;
        }
      } catch (error) {
        console.error("Astroloji hatası:", error);
        const errMsg = `<span style="color: var(--danger)">Sunucu bağlantı hatası. Lütfen API servisinin çalıştığından emin olun.</span>`;
        dailyEl.innerHTML = errMsg;
        weeklyEl.innerHTML = errMsg;
        monthlyEl.innerHTML = errMsg;
      }
    });
  });

  btnAstroBack.addEventListener('click', () => {
    astrologyResult.style.display = 'none';
    astrologyGrid.style.display = 'grid'; // .zodiac-grid display grid kullanıyor
  });

  // Akordiyon mantığı
  const accordionHeaders = document.querySelectorAll('.accordion-header');
  accordionHeaders.forEach(header => {
    header.addEventListener('click', () => {
      const item = header.parentElement;
      const content = item.querySelector('.accordion-content');
      
      // Tıklanan zaten açıksa kapat
      if (item.classList.contains('active')) {
        item.classList.remove('active');
        content.style.display = 'none';
      } else {
        // Diğerlerini kapat (İsteğe bağlı, ben sadece tıklananı aç kapa yapıyorum veya diğerlerini de kapatabiliriz)
        document.querySelectorAll('.accordion-item').forEach(i => {
          i.classList.remove('active');
          i.querySelector('.accordion-content').style.display = 'none';
        });
        // Tıklananı aç
        item.classList.add('active');
        content.style.display = 'block';
      }
    });
  });

  // --- RÜYA ETKİLEŞİMLERİ ---
  const btnInterpretDream = document.getElementById('btn-interpret-dream');
  const dreamInputArea = document.getElementById('dream-input-area');
  const dreamResultArea = document.getElementById('dream-result-area');
  const dreamTextarea = document.getElementById('dream-textarea');
  const btnDreamBack = document.getElementById('btn-dream-back');
  const dreamContent = document.getElementById('dream-interpretation-content');

  btnInterpretDream.addEventListener('click', () => {
    const dreamText = dreamTextarea.value.trim();
    if (!dreamText) {
      alert("Lütfen yorumlanması için bir rüya anlatın.");
      return;
    }
    
    const resultModal = document.getElementById('reading-result-modal');
    const spinner = document.getElementById('loading-spinner');
    const contentDiv = document.getElementById('llm-reading-content');
    const saveBtn = document.getElementById('btn-save-reading');
    
    const readingId = Date.now().toString();
    let dHist = [];
    try {
      dHist = JSON.parse(localStorage.getItem('tarot_history_dream')) || [];
      if (!Array.isArray(dHist)) dHist = [];
    } catch(e) {
      dHist = [];
    }
    
    dHist.unshift({
      id: readingId,
      date: new Date().toISOString(),
      dreamText: dreamText,
      reading: "Bilinçaltının sembolleri çözümleniyor...",
      status: "⏳ Okunuyor..."
    });
    localStorage.setItem('tarot_history_dream', JSON.stringify(dHist));

    // Kullanıcıyı hemen geçmiş ekranına yönlendir
    alert("Rüyanızın sembolleri evrene iletildi. Yorum arka planda hazırlanıyor, hazır olduğunda ekranınıza yansıyacaktır.");
    showScreen(document.getElementById('history-screen'));
    if (typeof loadHistory === 'function') loadHistory();

    // Arka planda okuma isteğini gönder (Bekleme yapma)
    fetch('http://localhost:5000/api/dream/reading', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ dreamText: dreamText })
    })
    .then(response => {
      if (!response.ok) throw new Error(`HTTP Error: ${response.status}`);
      return response.json();
    })
    .then(data => {
      if (data.error) {
        const err = `<p style="color: var(--danger)">Hata: ${data.error}</p>`;
        updateHistoryStatus('tarot_history_dream', readingId, err, "❌ Hata");
        alert("Rüya yorumlanırken bir hata oluştu: " + data.error);
      } else {
        // Başarılı olunca güncelle ve popup göster
        updateHistoryStatus('tarot_history_dream', readingId, data.reading, "✅ Kaydedildi");
        
        contentDiv.innerHTML = data.reading;
        spinner.style.display = 'none';
        contentDiv.style.display = 'block';
        if(saveBtn) saveBtn.style.display = 'none'; // Zaten kaydedildi
        
        resultModal.classList.add('active');
        dreamTextarea.value = ''; 
      }
    })
    .catch(error => {
      console.error("Backend error:", error);
      const errText = `<p style="color: var(--danger)">Sunucu bağlantısı kurulamadı. Lütfen API servisinin çalıştığından emin olun.</p>`;
      updateHistoryStatus('tarot_history_dream', readingId, errText, "❌ Hata");
      alert("Kozmik bağ koptu! Lütfen arka plan servisinizin çalıştığından emin olun.");
    });
  });

  btnDreamBack.addEventListener('click', () => {
    dreamResultArea.style.display = 'none';
    dreamTextarea.value = '';
    dreamInputArea.style.display = 'block';
  });

  // --- PROFIL ETKİLEŞİMLERİ ---
  const profileDob = document.getElementById('profile-dob');
  const profileZodiac = document.getElementById('profile-zodiac');
  const profileAge = document.getElementById('profile-age');
  const btnSaveProfile = document.getElementById('btn-save-profile');

  profileDob.addEventListener('change', (e) => {
    calculateZodiacAndAge(e.target.value);
  });

  btnSaveProfile.addEventListener('click', () => {
    const username = document.getElementById('profile-username').value;
    const fullname = document.getElementById('profile-fullname').value;
    const dob = profileDob.value;

    localStorage.setItem('tarot_profile_username', username);
    localStorage.setItem('tarot_profile_fullname', fullname);
    localStorage.setItem('tarot_profile_dob', dob);

    alert("Kozmik profiliniz başarıyla güncellendi!");
  });



  // Profil verilerini sayfa açıldığında veya tab değiştiğinde yükleyebilmek için 
  // global bir listener veya loadHistory içine ekleyebiliriz.
  // navHistory tıklandığında (veya sayfa yüklendiğinde) profili yükle:
  document.getElementById('nav-history').addEventListener('click', () => {
    loadProfileData();
  });
}

// GEÇMİŞ YÖNETİMİ
function loadHistory() {
  loadProfileData();

  const tarotList = document.getElementById('history-list-tarot');
  const dreamList = document.getElementById('history-list-dream');

  let tarotHistory = [];
  try {
    tarotHistory = JSON.parse(localStorage.getItem('tarot_history_tarot')) || [];
    if (!Array.isArray(tarotHistory)) tarotHistory = [];
  } catch(e) {
    localStorage.removeItem('tarot_history_tarot');
  }

  let dreamHistory = [];
  try {
    dreamHistory = JSON.parse(localStorage.getItem('tarot_history_dream')) || [];
    if (!Array.isArray(dreamHistory)) dreamHistory = [];
  } catch(e) {
    localStorage.removeItem('tarot_history_dream');
  }

  // Tarot Yorumları
  if (tarotHistory.length === 0) {
    tarotList.innerHTML = `<div class="empty-history"><i class="fa-solid fa-box-open empty-icon"></i><p>Henüz kayıtlı bir tarot falınız bulunmuyor.</p></div>`;
  } else {
    tarotList.innerHTML = tarotHistory.map((item, index) => `
      <div class="history-item" style="flex-direction: column; align-items: flex-start;">
        <div class="history-item-info" style="width: 100%;">
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 10px; margin-bottom: 10px;">
            <span class="history-item-title">${item.title}</span>
            <div style="display: flex; align-items: center; gap: 10px;">
              <span style="font-size: 10px; padding: 3px 8px; border-radius: 10px; background: ${item.status === '⏳ Okunuyor...' ? 'rgba(255,165,0,0.2)' : 'rgba(0,255,0,0.1)'}; color: ${item.status === '⏳ Okunuyor...' ? 'orange' : '#7fff7f'};">${item.status || '✅ Okundu'}</span>
              <span class="history-item-date" style="font-size: 11px;">${new Date(item.date).toLocaleString()}</span>
            </div>
          </div>
          <p style="font-size: 13px; color: var(--text-muted); margin-bottom: 10px;"><strong>Niyet:</strong> ${item.question}</p>
          <div class="history-item-cards" style="margin-bottom: 15px; display: flex; gap: 10px; flex-wrap: wrap;">
            ${item.cards.map(c => `
              <div style="text-align: center;">
                <div class="history-item-card-mini ${!c.upright ? 'reversed' : ''}" style="width: 40px; height: 70px;">
                  <img src="assets/cards/${c.id}.jpg" alt="${c.name}">
                </div>
                <div style="font-size: 9px; margin-top: 5px; color: var(--text-muted); max-width: 45px; word-wrap: break-word;">${c.name}</div>
              </div>
            `).join('')}
          </div>
          <div style="margin-top: 10px;">
            <button class="btn btn-outline" onclick="openHistoryReading(${index}, 'tarot')"><i class="fa-solid fa-book-open"></i> Falı Tam Ekran Oku</button>
          </div>
        </div>
      </div>
    `).join('');
  }

  // Rüya Yorumları
  if (dreamHistory.length === 0) {
    dreamList.innerHTML = `<div class="empty-history"><i class="fa-solid fa-moon empty-icon"></i><p>Henüz yorumlanmış bir rüyanız bulunmuyor.</p></div>`;
  } else {
    dreamList.innerHTML = dreamHistory.map((item, index) => `
      <div class="history-item" style="flex-direction: column; align-items: flex-start;">
        <div class="history-item-info" style="width: 100%;">
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 10px; margin-bottom: 10px;">
            <span class="history-item-title"><i class="fa-solid fa-wand-magic-sparkles"></i> Mistik Rüya Analizi</span>
            <div style="display: flex; align-items: center; gap: 10px;">
              <span style="font-size: 10px; padding: 3px 8px; border-radius: 10px; background: ${item.status === '⏳ Okunuyor...' ? 'rgba(255,165,0,0.2)' : 'rgba(0,255,0,0.1)'}; color: ${item.status === '⏳ Okunuyor...' ? 'orange' : '#7fff7f'};">${item.status || '✅ Okundu'}</span>
              <span class="history-item-date" style="font-size: 11px;">${new Date(item.date).toLocaleString()}</span>
            </div>
          </div>
          <div style="background: rgba(255,255,255,0.02); padding: 10px; border-radius: 6px; margin-bottom: 15px; border-left: 2px solid rgba(255,255,255,0.1);">
            <p style="font-size: 12px; color: var(--text-muted); font-style: italic;">"${item.dreamText}"</p>
          </div>
          <div style="margin-top: 10px;">
            <button class="btn btn-outline" onclick="openHistoryReading(${index}, 'dream')"><i class="fa-solid fa-book-open"></i> Tabiri Tam Ekran Oku</button>
          </div>
        </div>
      </div>
    `).join('');
  }
}

function updateHistoryStatus(storageKey, id, readingText, status) {
  let hist = [];
  try {
    hist = JSON.parse(localStorage.getItem(storageKey)) || [];
  } catch(e) {
    return;
  }
  const itemIndex = hist.findIndex(h => h.id === id);
  if (itemIndex > -1) {
    hist[itemIndex].reading = readingText;
    hist[itemIndex].status = status;
    localStorage.setItem(storageKey, JSON.stringify(hist));
    if (typeof loadHistory === 'function') loadHistory();
  }
}

function clearHistory() {
  if (confirm('Tüm geçmiş kayıtlarınızı (Tarot ve Rüyalar) silmek istediğinize emin misiniz?')) {
    localStorage.removeItem('tarot_history_tarot');
    localStorage.removeItem('tarot_history_dream');
    loadHistory();
  }
}

// OKUMA BAŞLATMA
function startReadingFlow() {
  if (!wizardState.theme || !wizardState.question || !wizardState.cardsCount) {
    alert('Lütfen tüm seçimleri tamamlayın!');
    return;
  }

  selectedCards = [];
  currentDrawData = [];
  isShuffled = false;
  
  // Kalan desteyi oluştur (Netleştiriciler için 78 kartın tamamını ekle)
  remainingDeck = Object.keys(cardDatabase);

  const themeInfo = THEME_CONFIG[wizardState.theme];
  document.getElementById('reading-title').textContent = `${themeInfo.title} Açılımı (${wizardState.cardsCount} Kart)`;
  document.getElementById('reading-subtitle').textContent = `Niyet: "${getFinalQuestion()}"`;
  
  document.getElementById('instruction-text').textContent = 'Zihninizi boşaltın, sorunuza odaklanın ve "Karıştır" butonuna basın.';
  document.getElementById('reading-footer').style.display = 'none';
  document.getElementById('btn-shuffle').style.display = 'inline-flex';
  document.getElementById('btn-shuffle').disabled = false;
  document.getElementById('btn-shuffle').innerHTML = '<i class="fa-solid fa-shuffle"></i> Kartları Karıştır';
  
  isAutoDrawing = false;
  document.getElementById('btn-auto-draw').style.display = 'none';
  document.getElementById('btn-auto-draw').disabled = false;
  document.getElementById('btn-auto-draw').innerHTML = '<i class="fa-solid fa-wand-magic-sparkles"></i> Otomatik Seç';
  document.getElementById('deck-arc').style.pointerEvents = 'auto';

  showScreen(readingScreen);
  setupSlots();
  setupFannedDeck();
}

// YUVALARI DİNAMİK OLARAK HAZIRLA
function setupSlots() {
  const container = document.getElementById('slots-container');
  container.className = 'slots-container'; // sınıfları temizle
  container.innerHTML = '';

  const themeInfo = THEME_CONFIG[wizardState.theme];
  const count = wizardState.cardsCount;
  
  // Alt soru bazlı spesifik haneler varsa onu kullan, yoksa eski tema bazlı haneleri kullan
  const labels = (wizardState.question && wizardState.question.slots && wizardState.question.slots[count])
    ? wizardState.question.slots[count]
    : themeInfo.slots[count];

  if (count === 7) {
    container.classList.add('horseshoe');
  } else if (count === 11) {
    container.classList.add('celtic-cross');
  }

  labels.forEach((label, i) => {
    const slotWrapper = document.createElement('div');
    slotWrapper.className = 'slot-wrapper';
    slotWrapper.id = `slot-wrapper-${i}`;
    slotWrapper.dataset.pos = i + 1; // 1-indexed Kelt Haçı için
    
    // Simge atama
    let iconClass = 'fa-wand-magic-sparkles';
    if (label.includes('Geçmiş') || label.includes('geçmiş')) iconClass = 'fa-hourglass-start';
    else if (label.includes('Gelecek') || label.includes('gelecek')) iconClass = 'fa-hourglass-end';
    else if (label.includes('Şimdi') || label.includes('Mevcut') || label.includes('mevcut') || label.includes('şu an')) iconClass = 'fa-hourglass-half';
    else if (label.includes('Tavsiye') || label.includes('tavsiye') || label.includes('yapmalı')) iconClass = 'fa-lightbulb';
    else if (label.includes('Zorluk') || label.includes('Engel') || label.includes('engel') || label.includes('korku')) iconClass = 'fa-triangle-exclamation';
    else if (label.includes('Bilinçaltı') || label.includes('bilinçaltı') || label.includes('gizli')) iconClass = 'fa-brain';
    else if (label.includes('Çevre') || label.includes('çevre') || label.includes('Aile') || label.includes('Arkadaş')) iconClass = 'fa-people-arrows';
    else if (label.includes('Güç') || label.includes('Duruş') || label.includes('duruş') || label.includes('rolüm')) iconClass = 'fa-shield-halved';
    else if (label.includes('Netleştirici') || label.includes('Nihai') || label.includes('nihai') || label.includes('sonuç') || label.includes('Sonuç')) iconClass = 'fa-circle-plus';
    else if (label.includes('partner') || label.includes('Partner') || label.includes('hissediyor')) iconClass = 'fa-heart';
    else if (label.includes('ihtimal') || label.includes('potansiyel') || label.includes('Potansiyel')) iconClass = 'fa-star';

    slotWrapper.innerHTML = `
      <span class="slot-number">${i + 1}. Kart</span>
      <span class="slot-card-name" id="slot-card-name-${i}"></span>
      <div class="card-area-wrapper" id="card-area-${i}" style="position: relative; display: flex; gap: 10px; align-items: center;">
        <div class="card-slot-placeholder ${i === 0 ? 'active' : ''}" id="slot-${i}">
          <i class="fa-solid ${iconClass}"></i>
          <span>Seçiniz</span>
        </div>
      </div>
      <span class="slot-desc">${label}</span>
    `;
    container.appendChild(slotWrapper);
  });
}

// 78 KARTLIK DESTE YELPAZESİ
function setupFannedDeck() {
  const deckArc = document.getElementById('deck-arc');
  deckArc.innerHTML = '';
  
  const totalCards = 78;
  const angleRange = 90;
  const radius = 350;
  
  for (let i = 0; i < totalCards; i++) {
    const cardElement = document.createElement('div');
    cardElement.className = 'deck-card';
    cardElement.dataset.index = i;

    const angle = ((i / (totalCards - 1)) - 0.5) * angleRange;
    const rad = angle * Math.PI / 180;
    const x = Math.sin(rad) * radius;
    const y = (1 - Math.cos(rad)) * radius;

    cardElement.style.transform = `translateX(${x}px) translateY(${y}px) rotate(${angle}deg)`;
    cardElement.style.zIndex = i;

    cardElement.addEventListener('click', () => selectCard(i, cardElement));
    deckArc.appendChild(cardElement);
  }
}

// DESTE KARIŞTIRMA
function shuffleDeck() {
  if (isShuffled) return;
  
  const cards = document.querySelectorAll('.deck-arc .deck-card');
  const shuffleBtn = document.getElementById('btn-shuffle');
  shuffleBtn.disabled = true;
  shuffleBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Karıştırılıyor...';

  cards.forEach(card => {
    card.style.transform = `translateX(0px) translateY(10px) rotate(0deg)`;
  });

  setTimeout(() => {
    cards.forEach(card => {
      const offset = (Math.random() - 0.5) * 80;
      card.style.transform = `translateX(${offset}px) translateY(10px) rotate(${(Math.random() - 0.5) * 15}deg)`;
    });
  }, 600);

  setTimeout(() => {
    const radius = 350;
    const angleRange = 90;
    const totalCards = 78;

    cards.forEach((card, i) => {
      const angle = ((i / (totalCards - 1)) - 0.5) * angleRange;
      const rad = angle * Math.PI / 180;
      const x = Math.sin(rad) * radius;
      const y = (1 - Math.cos(rad)) * radius;
      card.style.transform = `translateX(${x}px) translateY(${y}px) rotate(${angle}deg)`;
    });

    isShuffled = true;
    shuffleBtn.style.display = 'none';
    document.getElementById('btn-auto-draw').style.display = 'inline-flex';
    document.getElementById('instruction-text').textContent = 'Zihninizi sorunuza odaklayarak desteden kartlarınızı seçin.';
  }, 1400);
}

// KART ÇEKME VE YERLEŞTİRME
function selectCard(cardIndex, cardElement) {
  if (!isShuffled) {
    alert('Lütfen önce kartları karıştırın!');
    return;
  }

  const maxSelections = wizardState.cardsCount;
  if (selectedCards.length >= maxSelections) return;

  if (selectedCards.includes(cardIndex)) return;

  selectedCards.push(cardIndex);
  cardElement.classList.add('selected');

  const slotIndex = selectedCards.length - 1;
  const placeholder = document.getElementById(`slot-${slotIndex}`);
  
  // Bir sonraki yuvayı görsel olarak aktif et
  if (slotIndex < maxSelections - 1) {
    const nextPlaceholder = document.getElementById(`slot-${slotIndex + 1}`);
    if (nextPlaceholder) nextPlaceholder.classList.add('active');
  }

  // Kalan desteden rastgele bir kart çek ve çıkar
  const randomIndex = Math.floor(Math.random() * remainingDeck.length);
  const randomKey = remainingDeck.splice(randomIndex, 1)[0];
  
  const cardData = cardDatabase[randomKey];
  const allowReversed = document.getElementById('check-allow-reversed').checked;
  const upright = allowReversed ? (Math.random() > 0.3) : true; // %70 düz, %30 ters (seçenek aktifse)

  currentDrawData.push({
    code: randomKey,
    name: cardData.name,
    englishName: cardData.englishName,
    upright: upright,
    suit: cardData.suit,
    positionLabel: (wizardState.question && wizardState.question.slots && wizardState.question.slots[maxSelections])
      ? wizardState.question.slots[maxSelections][slotIndex]
      : THEME_CONFIG[wizardState.theme].slots[maxSelections][slotIndex]
  });

  // Yuvayı 3D kart yapısına çevir
  placeholder.outerHTML = `
    <div class="card-container" id="drawn-card-${slotIndex}" onclick="flipCard(${slotIndex})">
      <div class="card-inner" id="card-inner-${slotIndex}">
        <div class="card-back"></div>
        <div class="card-front">
          <img src="assets/cards/${randomKey}.jpg" alt="${cardData.name}">
        </div>
      </div>
    </div>
  `;

  // Kart adını slot-number altına yaz
  const cardNameEl = document.getElementById(`slot-card-name-${slotIndex}`);
  if (cardNameEl) {
    cardNameEl.textContent = upright ? cardData.name : `${cardData.name} (ters)`;
    cardNameEl.style.color = upright ? 'rgba(212,175,55,0.9)' : 'rgba(255,100,100,0.9)';
  }

  // Kartın üstüne "Netleştirici Kart" butonu yerleştir (reveal edildikten sonra görünecek şekilde CSS/JS ile yöneteceğiz)
  const cardArea = document.getElementById(`card-area-${slotIndex}`);
  const clarifyWrapper = document.createElement('div');
  clarifyWrapper.className = 'btn-clarify-wrapper';
  clarifyWrapper.id = `clarify-wrapper-${slotIndex}`;
  clarifyWrapper.style.display = 'none'; // İlk etapta gizli
  clarifyWrapper.innerHTML = `
    <button class="btn-clarify" onclick="drawClarifier(event, ${slotIndex})" title="Bu konuya netlik getirmek için ek bir kart çekin.">
      <i class="fa-solid fa-wand-magic"></i>
    </button>
  `;
  cardArea.appendChild(clarifyWrapper);

  // Tüm kartlar seçildi mi?
  if (selectedCards.length === maxSelections) {
    document.getElementById('instruction-text').textContent = 'Kartlarınız hazır. Üzerlerine tıklayarak tek tek açın ya da tümünü birden yorumlayın.';
    document.getElementById('reading-footer').style.display = 'flex';
    document.getElementById('btn-auto-draw').style.display = 'none';
  }
}

// OTOMATİK KART SEÇİMİ (AUTO DRAW)
function startAutoDraw() {
  if (isAutoDrawing) return;
  isAutoDrawing = true;
  document.getElementById('btn-auto-draw').disabled = true;
  document.getElementById('btn-auto-draw').innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Seçiliyor...';
  
  // Seçim sırasında kartlara tıklanmasını engelle
  document.getElementById('deck-arc').style.pointerEvents = 'none';

  performAutoDraw();
}

function performAutoDraw() {
  const maxSelections = wizardState.cardsCount;
  if (selectedCards.length >= maxSelections) {
    finishAutoDraw();
    return;
  }

  const cards = document.querySelectorAll('.deck-arc .deck-card');
  const availableIndices = [];
  cards.forEach(card => {
    const idx = parseInt(card.dataset.index, 10);
    if (!selectedCards.includes(idx)) {
      availableIndices.push({ index: idx, element: card });
    }
  });

  if (availableIndices.length === 0) {
    finishAutoDraw();
    return;
  }

  const randomChoice = availableIndices[Math.floor(Math.random() * availableIndices.length)];
  selectCard(randomChoice.index, randomChoice.element);

  if (selectedCards.length < maxSelections) {
    setTimeout(performAutoDraw, 200);
  } else {
    finishAutoDraw();
  }
}

function finishAutoDraw() {
  isAutoDrawing = false;
  document.getElementById('btn-auto-draw').disabled = false;
  document.getElementById('btn-auto-draw').style.display = 'none';
  document.getElementById('btn-auto-draw').innerHTML = '<i class="fa-solid fa-wand-magic-sparkles"></i> Otomatik Seç';
  document.getElementById('deck-arc').style.pointerEvents = 'auto';
}

// NETLEŞTİRİCİ KART ÇEKME MEKANİZMASI (CLARIFIER)
window.drawClarifier = function(event, slotIndex) {
  event.stopPropagation(); // Kart flip olayını tetiklemesin
  
  const cardArea = document.getElementById(`card-area-${slotIndex}`);
  const existingClarify = cardArea.querySelector('.clarifier-card-container');
  if (existingClarify) return; // Zaten çekilmişse tekrar çekme

  if (remainingDeck.length === 0) {
    alert('Destede kart kalmadı!');
    return;
  }

  // Butonu gizle (sadece 1 adet netleştirici çekilebilir)
  document.getElementById(`clarify-wrapper-${slotIndex}`).style.display = 'none';

  // Kalan desteden rastgele kart çek
  const randomIndex = Math.floor(Math.random() * remainingDeck.length);
  const randomKey = remainingDeck.splice(randomIndex, 1)[0];
  
  const cardData = cardDatabase[randomKey];
  const allowReversed = document.getElementById('check-allow-reversed').checked;
  const upright = allowReversed ? (Math.random() > 0.3) : true;

  // Çekilen netleştirici kartı sisteme ekle
  const clarifierData = {
    code: randomKey,
    name: `${cardData.name} (Netleştirici)`,
    englishName: cardData.englishName,
    upright: upright,
    suit: cardData.suit,
    positionLabel: `${currentDrawData[slotIndex].positionLabel} - Netleştirici`
  };
  
  // currentDrawData'ya bunu eklemiyoruz ki ana açılım bozulmasın, ancak detay modalı tıklandığında göstermek üzere karta veri olarak ekliyoruz
  const mainCard = document.getElementById(`drawn-card-${slotIndex}`);
  mainCard.dataset.clarifierCode = randomKey;
  mainCard.dataset.clarifierUpright = upright;

  // Arayüze ekle (Sağına yerleştir, küçük boyutlu)
  const clarifierHtml = document.createElement('div');
  clarifierHtml.className = 'card-container clarifier-card-container';
  clarifierHtml.style.width = '90px';
  clarifierHtml.style.height = '157px';
  clarifierHtml.style.cursor = 'pointer';
  
  // Tıklandığında netleştirici kartın detaylarını göstersin
  clarifierHtml.addEventListener('click', (e) => {
    e.stopPropagation();
    showCardDetail(randomKey, upright, clarifierData.positionLabel);
  });

  clarifierHtml.innerHTML = `
    <div class="card-inner flipped ${upright ? '' : 'reversed'}" style="box-shadow: 0 0 10px rgba(212, 175, 55, 0.4);">
      <div class="card-back"></div>
      <div class="card-front">
        <img src="assets/cards/${randomKey}.jpg" alt="${cardData.name}">
      </div>
    </div>
  `;

  cardArea.appendChild(clarifierHtml);
};

// KART REVEAL ETME (3D FLIP)
window.flipCard = function(slotIndex) {
  const cardInner = document.getElementById(`card-inner-${slotIndex}`);
  if (!cardInner) return;

  const cardData = currentDrawData[slotIndex];

  if (!cardInner.classList.contains('flipped')) {
    cardInner.classList.add('flipped');
    if (!cardData.upright) {
      cardInner.classList.add('reversed');
    }
    
    // Netleştirici butonunu göster
    setTimeout(() => {
      const clarifyBtn = document.getElementById(`clarify-wrapper-${slotIndex}`);
      if (clarifyBtn) clarifyBtn.style.display = 'block';
    }, 600);
  } else {
    // Zaten açılmışsa detay modalını göster
    showCardDetail(cardData.code, cardData.upright, cardData.positionLabel);
  }
};

// VIP ÖZEL SORU YARDIMCISI
function getFinalQuestion() {
  const customBox = document.getElementById('custom-question');
  if (customBox && customBox.value.trim() !== '') {
    return customBox.value.trim();
  }
  return wizardState.question?.q || "Bana rehberlik et.";
}

function copyReadingToClipboard() {
  const content = document.getElementById('llm-reading-content').innerText;
  navigator.clipboard.writeText(content).then(() => {
    alert("Okuma metni kopyalandı!");
  });
}

// TÜM KARTLARI AÇ VE SİNERJİ/GEÇMİŞ YÖNETİMİ
async function revealAllCards() {
  const max = wizardState.cardsCount;
  for (let i = 0; i < max; i++) {
    const cardInner = document.getElementById(`card-inner-${i}`);
    if (cardInner && !cardInner.classList.contains('flipped')) {
      flipCard(i);
    }
  }

  analyzeSynergies();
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

  const finalQuestion = getFinalQuestion();
  const selectedPersona = document.getElementById('select-persona')?.value || 'standard';

  const payload = {
    theme: wizardState.theme,
    question: finalQuestion,
    persona: selectedPersona,
    cards: currentDrawData.map(c => ({
      name: c.name,
      positionLabel: c.positionLabel,
      upright: c.upright
    }))
  };

  // 1. Profil Geçmişine "Okunuyor..." Olarak Ekle
  const readingId = Date.now().toString();
  let tHist = [];
  try {
    tHist = JSON.parse(localStorage.getItem('tarot_history_tarot')) || [];
    if (!Array.isArray(tHist)) tHist = [];
  } catch(e) {
    tHist = [];
  }
  tHist.unshift({
    id: readingId,
    date: new Date().toISOString(),
    title: THEME_CONFIG[wizardState.theme]?.title || "Tarot Açılımı",
    question: wizardState.question?.q || "",
    cards: currentDrawData.map(c => ({
      id: c.code,
      name: c.name,
      upright: c.upright
    })),
    reading: "Yıldızlar hizalanıyor, evrenin mesajı alınıyor...",
    status: "⏳ Okunuyor..."
  });
  localStorage.setItem('tarot_history_tarot', JSON.stringify(tHist));
  
  // Kullanıcıyı hemen geçmiş ekranına yönlendir
  alert("Evrenin fısıltılarını dinliyoruz... Yorumunuz arka planda hazırlanıyor. Hazır olduğunda ekranınıza yansıyacaktır.");
  showScreen(document.getElementById('history-screen'));
  if (typeof loadHistory === 'function') loadHistory();

  // Arka planda okuma isteğini gönder (Bekleme yapma)
  fetch('http://localhost:5000/api/tarot/reading', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  })
  .then(response => {
    if(!response.ok) throw new Error(`HTTP Error: ${response.status}`);
    return response.json();
  })
  .then(data => {
    const contentDiv = document.getElementById('llm-reading-content');
    const resultModal = document.getElementById('reading-result-modal');
    const spinner = document.getElementById('loading-spinner');
    const saveBtn = document.getElementById('btn-save-reading');

    if(data.error) {
      updateHistoryStatus('tarot_history_tarot', readingId, `<p style="color: var(--danger)">Hata: ${data.error}</p>`, "❌ Hata");
      alert("Evrensel bir kesinti oldu: " + data.error);
    } else {
      // İçeriği güncelle ve Pop-up'ı aç
      contentDiv.innerHTML = data.reading;
      updateHistoryStatus('tarot_history_tarot', readingId, data.reading, "✅ Kaydedildi");
      
      spinner.style.display = 'none';
      contentDiv.style.display = 'block';
      if(saveBtn) saveBtn.style.display = 'none'; // Zaten kaydedildi
      
      resultModal.classList.add('active');
    }
  })
  .catch(error => {
    console.error("Backend error:", error);
    const errText = `<p style="color: var(--danger)">Sunucu bağlantısı kurulamadı. Lütfen API servisinin çalıştığından emin olun.</p>`;
    updateHistoryStatus('tarot_history_tarot', readingId, errText, "❌ Hata");
    alert("Kozmik bağ koptu! Lütfen arka plan servisinizin çalıştığından emin olun.");
  });
}

// SİNERJİ DETEKTÖRÜ
function analyzeSynergies() {
  // Eski sinerji uyarısı varsa temizle
  const oldAlert = document.querySelector('.synergy-alert');
  if (oldAlert) oldAlert.remove();

  const codes = currentDrawData.map(c => c.code);
  let synergy = null;

  // 1. Ölüm (13) + Yıkılan Kule (16)
  if (codes.includes('13') && codes.includes('16')) {
    synergy = {
      title: "Kaotik Dönüşüm (Büyük Değişim Sinerjisi)",
      text: "Açılımınızda hem Ölüm hem de Yıkılan Kule kartı bir araya geldi. Bu, hayatınızda kaçınılmaz, ani ve sarsıcı bir değişimin yaşandığını; ancak çürük temeller üzerine kurulu olan her şeyin yıkılarak size yepyeni, özgür ve tertemiz bir sayfa açacağını müjdeler. Direnmeyi bırakmalı ve akışa teslim olmalısınız."
    };
  }
  // 2. Aşıklar (6) + Kupa Ası (c1)
  else if (codes.includes('6') && (codes.includes('c1') || codes.includes('c10'))) {
    synergy = {
      title: "Ruh Eşi / Ebedi Aşk Sinerjisi",
      text: "Aşıklar ve Kupa Ası/Onlusu kartlarının birlikteliği, duygusal dünyanızda muazzam bir sevgi patlaması, derin ruhsal uyum ve kadersel bağlar olduğunu gösterir. Mevcut ilişkiniz evlilikle taçlanabilir ya da hayatınızın aşkıyla tanışmak üzeresiniz. Kalbinizin sesini sonuna kadar dinleyin."
    };
  }
  // 3. Şeytan (15) + Ay (18)
  else if (codes.includes('15') && codes.includes('18')) {
    synergy = {
      title: "İllüzyon ve Esaret Sinerjisi",
      text: "Şeytan ve Ay kartları birlikte geldiğinde zihninizde derin korkular, belirsizlikler ve takıntılar olduğunu gösterir. Çevrenizde dönen yalanlara, arkadan iş çeviren insanlara karşı dikkatli olmalı ve kendinizi kısıtlayan toksik alışkanlıklarınızdan özgürleşmek için zihninizi netleştirmelisiniz."
    };
  }
  // 4. Güneş (19) + Dünya (21)
  else if (codes.includes('19') && codes.includes('21')) {
    synergy = {
      title: "Kozmik Zirve (Mutlak Zafer Sinerjisi)",
      text: "Güneş ve Dünya kartlarının bu görkemli birlikteliği, Tarot'un en büyük zafer işaretidir. Verdiğiniz tüm emeklerin karşılığını tam olarak alacağınız, hayatınızda bir projenin, hedefin veya dönemin muhteşem bir başarı ve mutlulukla tamamlanacağı bir süreçtesiniz. Evrenin tadını çıkarın!"
    };
  }

  if (synergy) {
    const container = document.getElementById('slots-container');
    const synergyHtml = document.createElement('div');
    synergyHtml.className = 'synergy-alert';
    synergyHtml.innerHTML = `
      <div class="synergy-icon"><i class="fa-solid fa-wand-magic-sparkles"></i></div>
      <div class="synergy-content">
        <h4>${synergy.title}</h4>
        <p>${synergy.text}</p>
      </div>
    `;
    // Ekranda kart yuvalarının üstüne yerleştir
    container.parentNode.insertBefore(synergyHtml, container);
  }
}


// DETAYLI YORUM MODALI
function showCardDetail(cardCode, upright, positionLabel) {
  const cardData = cardDatabase[cardCode];
  if (!cardData) return;

  // Görsel ve çerçeveyi ayarla
  const modalImg = document.getElementById('modal-card-img');
  modalImg.src = `assets/cards/${cardCode}.jpg`;
  const imgWrapper = document.getElementById('modal-card-img-wrapper');
  
  // Eğer özel olarak okuma ekranından (Ters açılmış şekilde) tıklandıysa görseli ters çevir.
  // Kütüphaneden tıklandığında düz (upright=true) gelecektir.
  if (upright) {
    imgWrapper.classList.remove('reversed');
    document.getElementById('modal-card-orientation').textContent = 'Tarot Kartı';
  } else {
    imgWrapper.classList.add('reversed');
    document.getElementById('modal-card-orientation').textContent = 'Ters Açılmış';
  }

  // Kart adı ve açılım pozisyonu
  const displayTitle = positionLabel ? `${cardData.name} (${positionLabel})` : cardData.name;
  document.getElementById('modal-card-name').textContent = displayTitle;
  
  // Astrolojik ve Element Bağlantısı
  const astroContainer = document.getElementById('modal-card-astrology');
  const suitKey = cardData.type === 'major' ? 'major' : cardData.suit;
  astroContainer.innerHTML = `<span style="text-shadow: 0 0 5px var(--gold-glow); font-weight: 500;">${SUIT_ASTROLOGY[suitKey]}</span>`;

  // Anahtar kelimeler (Hem düz hem ters kelimeleri birleştirip gösterelim)
  const keywordsContainer = document.getElementById('modal-keywords');
  keywordsContainer.innerHTML = '';
  
  const allKeywords = [...cardData.upright.keywords, ...cardData.reversed.keywords];
  const uniqueKeywords = [...new Set(allKeywords)]; // Tekrarları kaldır
  
  uniqueKeywords.forEach(kw => {
    const span = document.createElement('span');
    span.className = 'keyword-tag';
    span.textContent = kw;
    keywordsContainer.appendChild(span);
  });

  // Metinleri yerleştir (Düz ve Ters Alt Alta)
  const generalHTML = `
    <div style="margin-bottom: 20px;">
      <h4 style="color: var(--gold); margin-bottom: 8px; font-family: var(--font-serif); border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 5px;">Düz Anlamı</h4>
      <p style="opacity: 0.9;">${cardData.upright.general}</p>
    </div>
    <div>
      <h4 style="color: #ff4d4d; margin-bottom: 8px; font-family: var(--font-serif); border-bottom: 1px solid rgba(255,77,77,0.2); padding-bottom: 5px;">Ters Anlamı</h4>
      <p style="opacity: 0.9;">${cardData.reversed.general}</p>
    </div>
  `;
  document.getElementById('text-general').innerHTML = generalHTML;

  const loveHTML = `
    <div style="margin-bottom: 20px;">
      <h4 style="color: var(--gold); margin-bottom: 8px; font-family: var(--font-serif); border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 5px;">Düz Anlamı</h4>
      <p style="opacity: 0.9;">${cardData.upright.love}</p>
    </div>
    <div>
      <h4 style="color: #ff4d4d; margin-bottom: 8px; font-family: var(--font-serif); border-bottom: 1px solid rgba(255,77,77,0.2); padding-bottom: 5px;">Ters Anlamı</h4>
      <p style="opacity: 0.9;">${cardData.reversed.love}</p>
    </div>
  `;
  document.getElementById('text-love').innerHTML = loveHTML;

  const careerHTML = `
    <div style="margin-bottom: 20px;">
      <h4 style="color: var(--gold); margin-bottom: 8px; font-family: var(--font-serif); border-bottom: 1px solid rgba(212,175,55,0.2); padding-bottom: 5px;">Düz Anlamı</h4>
      <p style="opacity: 0.9;">${cardData.upright.career}</p>
    </div>
    <div>
      <h4 style="color: #ff4d4d; margin-bottom: 8px; font-family: var(--font-serif); border-bottom: 1px solid rgba(255,77,77,0.2); padding-bottom: 5px;">Ters Anlamı</h4>
      <p style="opacity: 0.9;">${cardData.reversed.career}</p>
    </div>
  `;
  document.getElementById('text-career').innerHTML = careerHTML;

  // Seçilen temaya göre ilgili yorum sekmesini otomatik aktif yap
  let defaultTab = 'tab-general';
  if (wizardState.theme === 'love') {
    defaultTab = 'tab-love';
  } else if (wizardState.theme === 'career' || wizardState.theme === 'finance') {
    defaultTab = 'tab-career';
  }
  switchTab(defaultTab);

  // Modalı göster
  document.getElementById('detail-modal').classList.add('active');
}

function closeModal() {
  document.getElementById('detail-modal').classList.remove('active');
}

function switchTab(tabId) {
  const tabBtns = document.querySelectorAll('.tab-btn');
  tabBtns.forEach(btn => {
    if (btn.getAttribute('data-tab') === tabId) {
      btn.classList.add('active');
    } else {
      btn.classList.remove('active');
    }
  });

  const tabContents = document.querySelectorAll('.tab-content');
  tabContents.forEach(content => {
    if (content.id === tabId) {
      content.classList.add('active');
    } else {
      content.classList.remove('active');
    }
  });
}


// KART KÜTÜPHANESİ SETUP
function setupLibrary() {
  const grid = document.getElementById('library-grid');
  if (grid.children.length > 0) return;

  grid.innerHTML = '';
  const keys = Object.keys(cardDatabase);
  
  keys.forEach(key => {
    const card = cardDatabase[key];
    const cardElement = document.createElement('div');
    cardElement.className = 'library-card';
    cardElement.dataset.suit = card.suit || 'major';
    cardElement.dataset.name = card.name.toLowerCase();
    cardElement.dataset.keywords = card.upright.keywords.join(' ').toLowerCase() + ' ' + card.reversed.keywords.join(' ').toLowerCase();

    cardElement.innerHTML = `
      <div class="library-card-img-wrapper">
        <img src="assets/cards/${key}.jpg" alt="${card.name}">
      </div>
      <span class="library-card-name" title="${card.name}">${card.name}</span>
    `;

    cardElement.addEventListener('click', () => showCardDetail(key, true));
    grid.appendChild(cardElement);
  });
}

function filterLibrary() {
  const searchQuery = document.getElementById('library-search').value.toLowerCase().trim();
  const activeFilter = document.querySelector('.btn-filter.active').getAttribute('data-filter');
  const cards = document.querySelectorAll('.library-grid .library-card');

  cards.forEach(card => {
    const cardSuit = card.dataset.suit;
    const cardName = card.dataset.name;
    const cardKeywords = card.dataset.keywords;

    let matchesFilter = false;
    if (activeFilter === 'all') matchesFilter = true;
    else if (activeFilter === 'major' && cardSuit === 'major') matchesFilter = true;
    else if (activeFilter === cardSuit) matchesFilter = true;

    let matchesSearch = false;
    if (searchQuery === '') {
      matchesSearch = true;
    } else {
      if (cardName.includes(searchQuery) || cardKeywords.includes(searchQuery)) {
        matchesSearch = true;
      }
    }
    card.style.display = (matchesFilter && matchesSearch) ? 'flex' : 'none';
  });
}

document.addEventListener('DOMContentLoaded', () => {
  const toggleBtn = document.getElementById('btn-toggle-orientation');
  if (toggleBtn) {
    toggleBtn.addEventListener('click', () => {
      // Mevcut durumun tersine çevirerek göster
      if (currentModalCardCode) {
        showCardDetail(currentModalCardCode, !currentModalUpright);
      }
    });
  }
});


window.openHistoryReading = function(index, type) {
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


window.updateHistoryStatus = function(storageKey, id, readingText, status) {
  let hist = JSON.parse(localStorage.getItem(storageKey)) || [];
  const index = hist.findIndex(item => item.id === id);
  if (index !== -1) {
    hist[index].reading = readingText;
    hist[index].status = status;
    localStorage.setItem(storageKey, JSON.stringify(hist));
    if (typeof loadHistory === 'function') loadHistory();
  }
};
