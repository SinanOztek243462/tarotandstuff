import json
import os

def generate_database():
    cards = {}

    # 1. 22 Major Arcana (Büyük Arkana) - Manuel ve Çok Detaylı
    major_arcana = [
        {
            "code": "0", "name": "Mecnun / Deli", "englishName": "The Fool", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Başlangıçlar", "Özgürlük", "Macera", "İnanç", "Spontanlık"],
                "general": "Hayatınızda yepyeni ve temiz bir sayfa açılıyor. Bilinmeyene doğru cesur bir adım atma zamanı. Risk almaktan korkmayın, evren sizi destekliyor.",
                "love": "Yeni ve heyecan verici bir ilişki başlayabilir. Partnerinizle spontane maceralara atılabilirsiniz.",
                "career": "Kariyerinizde yeni bir yön, yeni bir iş teklifi veya tamamen farklı bir sektöre geçiş görünüyor."
            },
            "reversed": {
                "keywords": ["Dikkatsizlik", "Pervasızlık", "Risk", "Gecikme"],
                "general": "Aptalca kararlar vermekten veya hazırlıksız adımlar atmaktan kaçının. Sorumluluk almaktan kaçıyor olabilirsiniz.",
                "love": "İlişkide kararsızlık, bağlanma korkusu veya partnerin sorumsuz davranışları can sıkabilir.",
                "career": "İş ortamında aceleci kararlar maddi kayba neden olabilir. Adım atmadan önce iyi düşünün."
            }
        },
        {
            "code": "1", "name": "Büyücü", "englishName": "The Magician", "type": "major", "suit": None,
            "upright": {
                "keywords": ["İrade Gücü", "Yaratıcılık", "Yetenek", "Odaklanma", "Tezahür"],
                "general": "İhtiyacınız olan tüm araçlar ve güç elinizde. Düşüncelerinizi gerçeğe dönüştürme potansiyeline sahipsiniz. Odaklanın ve harekete geçin.",
                "love": "Çekim gücünüzün çok yüksek olduğu bir dönem. İlişkinizi istediğiniz yöne yönlendirebilirsiniz.",
                "career": "Yaratıcı projelerde başarı, liderlik pozisyonları ve yeteneklerinizi sergileyerek takdir toplama zamanı."
            },
            "reversed": {
                "keywords": ["Manipülasyon", "Kötüye Kullanım", "Boşa Harcanan Potansiyel"],
                "general": "Yeteneklerinizi boşa harcıyor veya insanları manipüle etmeye çalışıyor olabilirsiniz. Planlarınızı ertelemek zorunda kalabilirsiniz.",
                "love": "Partnerinize karşı dürüst olmama veya manipülatif davranışlarla karşılaşma riski var.",
                "career": "Yeteneklerinizin farkında değilsiniz ya da iş yerinde arkadan dönen işlere dikkat etmelisiniz."
            }
        },
        {
            "code": "2", "name": "Azize", "englishName": "The High Priestess", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Sezgi", "Bilinçaltı", "Sırlar", "Gizem", "İçsel Bilgi"],
                "general": "Mantıktan ziyade sezgilerinize güvenme zamanı. Rüyalarınıza ve iç sesinize kulak verin. Sırlar yakında açığa çıkabilir.",
                "love": "Duyguların derinden yaşandığı ama dışarıya pek yansıtılmadığı, gizemli ve çekici bir aşk süreci.",
                "career": "İş hayatında acele karar vermeyin. Bilgileri toplayın ve doğru anı sezgilerinizle bekleyin."
            },
            "reversed": {
                "keywords": ["Yüzeysellik", "Gizli Gündemler", "İç Sesi Bastırmak"],
                "general": "İç sesinizi görmezden geliyorsunuz. Dedikodulara veya çevrenizdeki gizli düşmanlıklara karşı dikkatli olun.",
                "love": "İlişkide gizlenen sırlar ortaya çıkabilir ya da güven problemleri yaşanabilir.",
                "career": "İş yerinde bazı bilgilerin sizden saklandığını hissedebilirsiniz. Sezgilerinize kulak vermelisiniz."
            }
        },
        {
            "code": "3", "name": "İmparatoriçe", "englishName": "The Empress", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Bolluk", "Yaratıcılık", "Doğa", "Bereket", "Annelik"],
                "general": "Hayatınızın her alanında büyüme, bereket ve üretim dönemi. Doğa ile bağ kurmak ve sanatsal projelere yönelmek için harika bir zaman.",
                "love": "Sevgi dolu, besleyici ve şefkatli bir ilişki. Aile kurma, evlilik veya hamilelik haberleri gündeme gelebilir.",
                "career": "Girişimlerinizin meyve vereceği, finansal olarak rahatlayacağınız ve yaratıcı fikirlerin kazanç sağlayacağı bir dönem."
            },
            "reversed": {
                "keywords": ["Yaratıcı Blokaj", "Aşırı Koruyuculuk", "Muhtaçlık", "Kısırlık"],
                "general": "Kendinizi tükenmiş veya üretemez hissediyor olabilirsiniz. Çevrenizdekilere aşırı müdahale etmekten kaçının.",
                "love": "İlişkide aşırı boğucu veya kontrolcü davranıyor olabilirsiniz. Kendi alanınıza ihtiyacınız var.",
                "career": "İş hayatında durgunluk veya emeklerinizin karşılığını alamama hissi yaşayabilirsiniz."
            }
        },
        {
            "code": "4", "name": "İmparator", "englishName": "The Emperor", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Otorite", "Düzen", "Yapı", "Koruma", "Disiplin"],
                "general": "Hayatınızda mantık, düzen ve disiplin hakim olmalı. Kararlı adımlar atmalı ve sınırlarınızı net bir şekilde çizmelisiniz.",
                "love": "Güvenli, istikrarlı ama kuralları olan bir ilişki. Partnerinizin koruyucu yönü ön planda olabilir.",
                "career": "Liderlik pozisyonuna yükselme, organizasyon yeteneği ve otoritenizi kabul ettirme zamanı."
            },
            "reversed": {
                "keywords": ["Tiranlık", "Esneklik Eksikliği", "Kontrol Arzusu", "Disiplinsizlik"],
                "general": "Aşırı katı, inatçı veya baskıcı davranıyor olabilirsiniz. Ya da hayatınızda kontrolü tamamen kaybetmişsinizdir.",
                "love": "İlişkide aşırı kıskançlık, kısıtlayıcı kurallar ve ego çatışmaları yaşanabilir.",
                "career": "İş yerinde baskıcı bir yöneticiyle sorunlar veya organize olamama yüzünden başarısızlık."
            }
        },
        {
            "code": "5", "name": "Aziz", "englishName": "The Hierophant", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Gelenekler", "Ruhani Rehberlik", "Eğitim", "Kurumlar", "Uyum"],
                "general": "Geleneksel değerlere ve toplumsal kurallara uyma dönemi. Bir mentordan akıl almak veya eğitime başlamak size iyi gelecektir.",
                "love": "Geleneksel evlilik, nişan gibi resmi adımların atılabileceği, saygın temellere dayalı bir ilişki.",
                "career": "Kurumsal şirketlerde veya büyük organizasyonlarda kurallara uyarak yükseleceğiniz bir dönem."
            },
            "reversed": {
                "keywords": ["İsyan", "Alışılmadık Yollar", "Dogma", "Kısıtlamalar"],
                "general": "Eski kalıplara baş kaldırıyor ve kendi doğrularınızı arıyorsunuz. Dogmatik düşüncelerden uzaklaşmalısınız.",
                "love": "İlişkide alışılagelmiş kuralların dışına çıkma, özgürlük arayışı veya toplumsal baskılara isyan.",
                "career": "Geleneksel iş yöntemlerini reddedip yenilikçi ve sıra dışı projelere yönelme isteği."
            }
        },
        {
            "code": "6", "name": "Aşıklar", "englishName": "The Lovers", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Uyum", "Aşk", "İlişkiler", "Seçimler", "Değerler Dengesi"],
                "general": "Hayatınızda önemli kararlar alma ve değerlerinizi sorgulama aşamasındasınız. Uyumlu ortaklıklar ve kalpten verilen kararlar ön planda.",
                "love": "Ruh ikinizi bulma, derin duygusal bağlar ve ilişkide tam bir uyum ve bağlılık dönemi.",
                "career": "İş ortaklıklarında karşılıklı güven ve uyum. İki seçenek arasında kalpten gelen kararı seçme durumu."
            },
            "reversed": {
                "keywords": ["Uyumsuzluk", "Dengesizlik", "Yanlış Seçimler", "İçsel Çatışma"],
                "general": "Aldığınız kararlarda kendinizle çelişiyorsunuz. Değerlerinizle örtüşmeyen yollara sapmış olabilirsiniz.",
                "love": "İlişkide iletişim kopukluğu, soğukluk veya üçüncü kişilerin yarattığı dengesizlikler.",
                "career": "Ortaklıklarda anlaşmazlıklar veya iş hayatında yanlış yönü seçmiş olma pişmanlığı."
            }
        },
        {
            "code": "7", "name": "Araba", "englishName": "The Chariot", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Zafer", "İrade Gücü", "Kararlılık", "Kontrol", "Odaklanma"],
                "general": "Zorlukların üstesinden gelerek zafere ulaşacaksınız. İradenizi ortaya koyun, hedefinize kilitlenin ve yoldan sapmayın.",
                "love": "Aşkta ne istediğini bilmek ve partneri kazanmak için kararlı adımlar atmak. Birlikte seyahat.",
                "career": "Projelerde büyük başarılar, rakipleri geride bırakma ve kariyer hedeflerine hızlı adımlarla ilerleme."
            },
            "reversed": {
                "keywords": ["Kontrol Kaybı", "Yönsüzlük", "Saldırganlık", "Engeller"],
                "general": "Enerjinizi yanlış yönlendiriyor olabilirsiniz. Engeller karşısında pes etmek üzere olabilirsiniz, durup yönünüzü gözden geçirin.",
                "love": "İlişkide aşırı aceleci veya baskıcı olmak sorun yaratabilir. Akışına bırakmalısınız.",
                "career": "Hedeflerinizden saptığınızı hissedebilirsiniz. Motivasyon kaybı ve engeller can sıkabilir."
            }
        },
        {
            "code": "8", "name": "Güç", "englishName": "Strength", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Cesaret", "İçsel Güç", "Sabır", "Şefkat", "Etki Etmek"],
                "general": "Kaba kuvvetle değil, sabır ve şefkatle sorunları çözeceksiniz. İçinizdeki vahşi duyguları ehlileştirme ve sakin kalma zamanı.",
                "love": "Partnerinize sabırla yaklaşarak aradaki buzları eritebilir, ilişkiyi sevgiyle güçlendirebilirsiniz.",
                "career": "Zor işlerin altından sakinlikle ve profesyonellikle kalkarak iş yerinde saygınlık kazanma."
            },
            "reversed": {
                "keywords": ["Kendine Güvensizlik", "Zayıflık", "Ham Kuvvet", "Korku"],
                "general": "Kendinize olan inancınızı kaybetmiş durumdasınız. Korkularınızın sizi yönetmesine izin vermeyin, içsel gücünüzü hatırlayın.",
                "love": "İlişkide güvensizlik, yetersizlik hissi veya ani öfke patlamalarıyla zarar verme riski.",
                "career": "Zorluklar karşısında çabuk yılma veya iş arkadaşlarına karşı gereksiz agresif tavırlar."
            }
        },
        {
            "code": "9", "name": "Ermiş", "englishName": "The Hermit", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Ruh Arayışı", "İçsel Yolculuk", "Yalnızlık", "Bilgelik", "Rehberlik"],
                "general": "Dış dünyadaki gürültüyü kapatıp kendi içinize dönme zamanı. Yalnız kalmak, düşünmek ve kendi gerçeğinizi bulmak size rehberlik edecektir.",
                "love": "İlişkilere ara verme, kendi beklentilerini anlama veya olgun bir partnerle derin sohbetler.",
                "career": "Kariyer hedeflerinizi sorguladığınız, sessizce plan yaptığınız ve bilgi biriktirdiğiniz bir dönem."
            },
            "reversed": {
                "keywords": ["Yalnızlaşma", "Sürgün", "Paranoya", "Geri Çekilme"],
                "general": "Kendinizi dünyadan aşırı soyutlamış olabilirsiniz. Yalnızlık artık bilgelik değil, depresyon ve kasvet getirmeye başlamış olabilir.",
                "love": "Partnerden tamamen uzaklaşma, aşırı inatçılık veya yalnız kalma korkusu yüzünden yanlış kararlar.",
                "career": "İş arkadaşlarıyla iletişimi tamamen kesmek ve takım çalışmasından kaçınmak işlerinizi aksatabilir."
            }
        },
        {
            "code": "10", "name": "Kader Çarkı", "englishName": "Wheel of Fortune", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Şans", "Kader", "Değişim", "Dönüm Noktası", "Kozmik Döngü"],
                "general": "Şans rüzgarları yön değiştiriyor. Hayatınızda ani ve olumlu gelişmeler kapıda. Evrenin ritmine güvenin, her şey olması gerektiği gibi gidiyor.",
                "love": "Kadersel karşılaşmalar, ilişkide olumlu yönde büyük bir dönüm noktası veya sürpriz gelişmeler.",
                "career": "İş hayatında beklenmedik fırsatlar, terfi, talih kuşu veya işlerin açılması."
            },
            "reversed": {
                "keywords": ["Kötü Şans", "Direnç", "Kırılan Döngü", "Kontrol Edilemeyen Güçler"],
                "general": "Şu an şanssız bir dönemde gibi hissedebilirsiniz. Değişime direnmek yerine akışa teslim olmalı ve bu dönemin de geçici olduğunu bilmelisiniz.",
                "love": "İlişkide tekrarlayan hatalar veya dış etkenler yüzünden yaşanan şanssızlıklar.",
                "career": "İşlerin planlandığı gibi gitmemesi, finansal dalgalanmalar. Yatırım yaparken temkinli olun."
            }
        },
        {
            "code": "11", "name": "Adalet", "englishName": "Justice", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Adalet", "Dürüstlük", "Hakikat", "Karma", "Hukuksal Konular"],
                "general": "Ne ekerseniz onu biçeceksiniz. Dürüst olun, kararlarınızı objektif verin. Hak yerini bulacak ve adalet sağlanacaktır.",
                "love": "İlişkide dürüstlük, eşitlik ve karşılıklı saygı. Sorunların konuşularak adilce çözülmesi.",
                "career": "Sözleşmeler, hukuki davaların lehinize sonuçlanması ve iş yerinde hak ettiğiniz değeri görme."
            },
            "reversed": {
                "keywords": ["Adaletsizlik", "Dürüst Olmamak", "Sorumluluktan Kaçmak"],
                "general": "Haksızlığa uğradığınızı hissedebilirsiniz ya da yaptığınız bir hatanın sorumluluğundan kaçmaya çalışıyorsunuzdur. Gerçeklerle yüzleşin.",
                "love": "İlişkide eşitsizlik, haksız suçlamalar veya partnerlerden birinin dürüst davranmaması.",
                "career": "İş yerinde adaletsiz uygulamalar, hak ettiğiniz terfiyi alamama veya sözleşme sorunları."
            }
        },
        {
            "code": "12", "name": "Asılan Adam", "englishName": "The Hanged Man", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Perspektif Değişimi", "Fedakarlık", "Duraklama", "Teslimiyet"],
                "general": "Hayatınız şu an duraklama döneminde olabilir. Olaylara farklı bir açıdan bakın. Bazen durmak ve beklemek, en büyük ilerlemedir.",
                "love": "İlişkide acele etmeme dönemi. Karşılıklı fedakarlıklar yapılması gerekebilir.",
                "career": "Projelerde beklemeler yaşanabilir. Bu süreyi planlarınızı revize etmek ve strateji kurmak için kullanın."
            },
            "reversed": {
                "keywords": ["Gecikme", "Direnç", "Boşuna Fedakarlık", "Eylemsizlik"],
                "general": "Hayatınızdaki duraklamadan sıkılmış ama harekete geçmek için de bir şey yapmıyor olabilirsiniz. Boşuna kendinizi feda etmeyin.",
                "love": "İlişkide pat durumu, kararsızlığın uzaması veya boşuna çaba harcadığınızı hissetmek.",
                "career": "İş yerinde çabalarınızın karşılık bulmaması ve kendinizi kurban edilmiş hissetmeniz."
            }
        },
        {
            "code": "13", "name": "Ölüm", "englishName": "Death", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Dönüşüm", "Sonlanmalar", "Yeni Başlangıçlar", "Bırakmak"],
                "general": "Korkmayın, bu fiziksel bir ölüm değildir. Hayatınızda artık size hizmet etmeyen bir dönemin kapanıp, yepyeni bir dönemin başlayacağını müjdeler.",
                "love": "Miadı dolmuş bir ilişkinin bitişi ya da mevcut ilişkide eski kötü alışkanlıkların tamamen terk edilmesi.",
                "career": "Eski işinizden ayrılmak, yeni bir kariyer yoluna girmek veya eski iş yapış şekillerini tamamen değiştirmek."
            },
            "reversed": {
                "keywords": ["Değişime Direnmek", "Eskiyi Bırakamamak", "Korku"],
                "general": "Kaçınılmaz olan değişime direniyorsunuz. Eskimiş şeylere tutunmak size sadece acı veriyor. Bırakın gitsin ki yenisi gelebilsin.",
                "love": "Bitmesi gereken bir ilişkiyi zorla sürdürmeye çalışmak veya eski sevgilinin yasını tutmaya devam etmek.",
                "career": "Gelişmeyen bir işte takılı kalmak, yeni fikirlere kendinizi tamamen kapatmak."
            }
        },
        {
            "code": "14", "name": "Denge", "englishName": "Temperance", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Denge", "Uyum", "Sabır", "Sentez", "Ilımlılık"],
                "general": "Hayatınızda dengeyi bulma zamanı. Aşırılıklardan kaçının, sakin olun ve sabredin. Zıtlıkları bir araya getirerek harika çözümler üreteceksiniz.",
                "love": "Huzurlu, dengeli ve karşılıklı anlayışa dayalı şifalı bir ilişki süreci.",
                "career": "İş hayatında stresi iyi yönetmek, diplomatik yaklaşımlar sergilemek ve uyumlu iş ortaklıkları."
            },
            "reversed": {
                "keywords": ["Dengesizlik", "Aşırılık", "Uyumsuzluk", "Aceleci Davranmak"],
                "general": "Hayatınızın dengesi şaşmış durumda. Aşırı harcamalar, aşırı duygusal tepkiler veya düzensiz yaşam tarzı size zarar veriyor olabilir.",
                "love": "İlişkide sık sık yaşanan tartışmalar, uyumsuzluk ve tarafların birbirini anlamaması.",
                "career": "İş ve özel hayat dengesini kuramamak, acele kararlar yüzünden işleri berbat etmek."
            }
        },
        {
            "code": "15", "name": "Şeytan", "englishName": "The Devil", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Bağımlılık", "Materyalizm", "Gölgeler", "Cinsellik", "Esaret"],
                "general": "Kendi yarattığınız zincirlerin esirisiniz. Maddi hırslara, kötü alışkanlıklara veya toksik durumlara aşırı bağlanmış olabilirsiniz. Özgürlüğünüzü geri kazanın.",
                "love": "Tutkulu ama toksik, bağımlılık yaratan ve takıntılı bir ilişki. Dikkatli olun.",
                "career": "Sadece para için yapılan, sizi köleleştiren bir iş veya iş yerindeki hırslı, entrikacı ortam."
            },
            "reversed": {
                "keywords": ["Zincirleri Kırmak", "Özgürleşme", "Farkındalık", "Ayrılma"],
                "general": "Sizi kısıtlayan bağımlılıklardan ve korkulardan sıyrılıyorsunuz. Gözünüzdeki perde kalkıyor ve özgürlüğünüzü ilan ediyorsunuz.",
                "love": "Toksik bir ilişkiden kurtulmak, takıntılardan vazgeçmek ve kendi değerini fark etmek.",
                "career": "Sizi sıkan iş koşullarından kurtulmak, borçları temizlemek veya yeni bağımsız bir yola girmek."
            }
        },
        {
            "code": "16", "name": "Yıkılan Kule", "englishName": "The Tower", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Ani Değişim", "Kaos", "Yıkım", "Aydınlanma", "Kurtuluş"],
                "general": "Yalanlar ve çürük temeller üzerine kurulu ne varsa yıkılıyor. Bu sarsıcı olay ilk başta kötü görünse de, sizi sahte durumlardan kurtaran kutsal bir müdahaledir.",
                "love": "İlişkide şok edici bir gerçeğin açığa çıkması, ani ayrılık veya ilişkideki tüm dengelerin altüst olması.",
                "career": "İşten ani ayrılma, şirkette büyük kriz veya projelerin tamamen iptal edilip baştan kurulması."
            },
            "reversed": {
                "keywords": ["Felaketi Önlemek", "Değişimi Geciktirmek", "Kaçınılmaz Olandan Kaçmak"],
                "general": "Yıkımı ertelemeye çalışıyorsunuz ama kaçınılmaz olanı durduramazsınız. Çürük yapıları ayakta tutmaya çalışmak enerjinizi boşa harcar.",
                "love": "Bitmesi an meselesi olan bir ilişkide krizleri halının altına süpürmek.",
                "career": "İş yerinde yaklaşan krizleri görmezden gelmek, riskleri yönetmekte geç kalmak."
            }
        },
        {
            "code": "17", "name": "Yıldız", "englishName": "The Star", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Umut", "İnanç", "İyileşme", "İlham", "Yenilenme"],
                "general": "Fırtınadan sonraki sakinlik ve umut ışığı. Yaralarınız iyileşiyor, evren size rehberlik ediyor. İnancınızı koruyun, dilekleriniz gerçekleşebilir.",
                "love": "Geleceğe umutla bakılan, ruhsal olarak şifa veren, sevgi dolu ve ilham verici bir ilişki.",
                "career": "Kariyerinizde parlayacağınız, yaratıcılığınızın zirvede olduğu ve hedeflerinize inançla ulaştığınız dönem."
            },
            "reversed": {
                "keywords": ["Umutsuzluk", "İnançsızlık", "Yaratıcı Kuraklık", "Hayal Kırıklığı"],
                "general": "Umutsuzluğa kapılmış durumdasınız. Evrenin sizi unuttuğunu düşünüyor olabilirsiniz. Pozitif enerjiye odaklanın, yıldızınız hala orada.",
                "love": "İlişkiye dair inancı yitirmek, hayal kırıklıkları ve karamsar düşünceler.",
                "career": "İş yerinde motivasyon eksikliği, hedeflere ulaşamayacağını düşünerek çalışmayı bırakmak."
            }
        },
        {
            "code": "18", "name": "Ay", "englishName": "The Moon", "type": "major", "suit": None,
            "upright": {
                "keywords": ["İllüzyon", "Korku", "Kaygı", "Sezgi", "Bilinçaltı"],
                "general": "Etrafınızda sis var, hiçbir şey göründüğü gibi değil. Korkularınız ve illüzyonlar sizi yanıltıyor olabilir. Gizli düşmanlıklara ve aldatmacalara karşı uyanık olun.",
                "love": "Belirsizliklerle dolu, kıskançlık veya gizli saklı işlerin döndüğü, kafa karıştırıcı bir ilişki.",
                "career": "İş ortamında net olmayan durumlar, arkanızdan dönen entrikalar. İmza atmadan önce şartları iyi okuyun."
            },
            "reversed": {
                "keywords": ["Korkuları Aşmak", "Gerçeğin Ortaya Çıkması", "Netlik"],
                "general": "Sis perdesi aralanıyor. Korkularınızın yersiz olduğunu görecek, yalanların farkına varacaksınız. Zihniniz netleşiyor.",
                "love": "İlişkideki şüphelerin ve yalanların son bulması, gerçeğin tatlı ya da acı bir şekilde öğrenilmesi.",
                "career": "İş yerindeki belirsizliklerin çözülmesi, gizli düşmanların kim olduğunun ortaya çıkması."
            }
        },
        {
            "code": "19", "name": "Güneş", "englishName": "The Sun", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Başarı", "Neşe", "Canlılık", "Gerçeklik", "Kutlama"],
                "general": "Tarot destesi içerisindeki en olumlu karttır. Tam başarı, mutluluk, sağlık ve neşe dolu bir dönem. Her şey aydınlanıyor ve parlıyorsunuz.",
                "love": "Mutluluk ve sevgi dolu, evlilikle sonuçlanabilecek harika bir ilişki. Partnerinizle uyumunuz zirvede.",
                "career": "İş hayatında büyük başarılar, terfi, projelerin parlaması ve finansal bolluk."
            },
            "reversed": {
                "keywords": ["Geçici Karamsarlık", "Aşırı Gurur", "Ertelenen Başarı"],
                "general": "Güneş hala orada ama önünü küçük bir bulut kapatmış. Aşırı egolu davranmaktan kaçının. Küçük aksaklıklar moralinizi bozmasın.",
                "love": "İlişkide ufak tefek anlaşmazlıklar veya partnerin aşırı benmerkezci tavırları.",
                "career": "İşte başarıya ulaşacaksınız ama beklediğinizden biraz daha uzun sürebilir. Sabırlı olun."
            }
        },
        {
            "code": "20", "name": "Mahkeme", "englishName": "Judgement", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Uyanış", "Yeniden Doğuş", "Muhakeme", "Karar Dönemi", "Çağrı"],
                "general": "Geçmiş değerlendirmesi yapma ve önemli bir karara varma zamanı. Ruhsal olarak uyandınız, geçmiş hatalarınızdan ders çıkarıp ileriye adım atın.",
                "love": "İlişkiye dair kesin kararlar verme, geçmiş sorunları geride bırakıp yeni bir sayfa açma.",
                "career": "Kariyerinizde önemli bir yol ayrımı. Doğru kararı vererek büyük bir dönüşüm yaşayacaksınız."
            },
            "reversed": {
                "keywords": ["Kendini Eleştirme", "Kararsızlık", "Geçmişe Takılı Kalmak", "Çağrıyı Reddetmek"],
                "general": "Kendinizi aşırı yargılıyor veya geçmiş pişmanlıklara takılıp kalıyorsunuz. Önünüze çıkan yeni fırsatları korkularınız yüzünden kaçırabilirsiniz.",
                "love": "Geçmişteki kavgaları tekrar tekrar gündeme getirmek, ilişkide kararsız kalmak.",
                "career": "İş hayatında kendinizden şüphe duymak, cesaret edip yeni sorumluluklar alamamak."
            }
        },
        {
            "code": "21", "name": "Dünya", "englishName": "The World", "type": "major", "suit": None,
            "upright": {
                "keywords": ["Tamamlanma", "Bütünlük", "Başarı", "Seyahat", "Tatmin"],
                "general": "Bir döngünün başarıyla tamamlanması. Büyük bir zafer kazandınız ve tüm dünya ayaklarınızın altında. Kendinizi tam, mutlu ve bütün hissediyorsunuz.",
                "love": "Umut ettiğiniz mutlu son. İlişkinin evlilik, bir araya gelme veya ortak bir hayali gerçekleştirme ile taçlanması.",
                "career": "Projelerin başarıyla sonuçlanması, uluslararası iş fırsatları veya kariyerde zirve noktası."
            },
            "reversed": {
                "keywords": ["Eksik Kalan İşler", "Kapanmamış Döngü", "Durgunluk"],
                "general": "Hedefinize çok yakınsınız ama hala tamamlanmamış küçük detaylar var. İşleri yarıda bırakmayın, son bir gayretle tamamlayın.",
                "love": "İlişkide tam olarak aradığını bulamama hissi, geçmişteki ilişkilerin tam olarak kafada bitirilememiş olması.",
                "career": "İşte bazı projelerin askıda kalması, hak edilen başarının son anda ertelenmesi."
            }
        }
    ]

    for card in major_arcana:
        cards[card["code"]] = card

    # 2. 56 Minor Arcana (Küçük Arkana) - Programatik & Anlamlı Üretici
    suits = {
        "c": {
            "tr_name": "Kupa", "eng_suit": "cups",
            "element": "Su (Duygular, sezgi, aşk, ilişkiler ve ruhsal durumlar)",
            "theme": "duygusal dünyanız, sevdiklerinizle olan ilişkileriniz ve içsel hisleriniz"
        },
        "w": {
            "tr_name": "Değnek", "eng_suit": "wands",
            "element": "Ateş (Tutku, eylem, enerji, yaratıcılık, kariyer hedefleri)",
            "theme": "tutkularınız, yaratıcı projeleriniz, hedefleriniz ve harekete geçme gücünüz"
        },
        "s": {
            "tr_name": "Kılıç", "eng_suit": "swords",
            "element": "Hava (Zihin, mantık, kararlar, çatışmalar ve iletişim)",
            "theme": "zihinsel durumunuz, aldığınız kararlar, karşılaştığınız zorluklar ve iletişiminiz"
        },
        "p": {
            "tr_name": "Tılsım", "eng_suit": "pentacles",
            "element": "Toprak (Maddiyat, iş, para, sağlık ve pratik/güvenli konular)",
            "theme": "maddi durumunuz, kariyeriniz, sağlığınız ve hayatınızın pratik güvenceleri"
        }
    }

    numbers = {
        1: {
            "name": "Ası", "eng": "Ace of",
            "concept": "Yepyeni bir başlangıç ve büyük bir potansiyel",
            "up_desc": "hayatınızda yepyeni bir sayfa açılıyor. Bu kart, elinize geçecek harika bir fırsatı ve taze bir enerjiyi temsil eder.",
            "rev_desc": "başlangıçların ertelendiğini veya önünüze çıkan bir fırsatı kaçırmak üzere olduğunuzu gösterir. İçsel engelleri aşmalısınız.",
            "love_up": "Kalbinizi ısıtacak taze bir aşkın veya ilişkide yepyeni ve heyecanlı bir sayfanın başlangıcı.",
            "love_rev": "Duygusal olarak kendinizi kapatmış hissediyor olabilirsiniz, hislerinizi ifade etmekten kaçınmayın.",
            "car_up": "İş hayatınızda karşınıza çıkacak yepyeni ve kazançlı bir proje veya kariyerinizde dönüm noktası olacak bir teklif.",
            "car_rev": "Kariyerinizdeki yeni adımların ertelenmesi veya finansal fırsatların beklenen sonucu vermemesi."
        },
        2: {
            "name": "İkilisi", "eng": "2 of",
            "concept": "Denge, ortaklıklar ve önemli kararlar",
            "up_desc": "önemli bir karar aşamasındasınız veya iki durum arasında denge kurmaya çalışıyorsunuz. Uyumlu ortaklıklar kurabilirsiniz.",
            "rev_desc": "dengelerin bozulduğunu veya karar vermekte çok zorlandığınızı gösterir. Kararsızlık sizi yıpratabilir.",
            "love_up": "Partnerinizle karşılıklı uyum, dengeli bir paylaşım ve ortak kararlar alma dönemi.",
            "love_rev": "İlişkide taraflardan birinin kararsızlığı veya iki kişi arasında kalma durumu.",
            "car_up": "İş ortaklıklarında başarı ve bütçenizi/zamanınızı dengeli bir şekilde yönetebilme becerisi.",
            "car_rev": "İş hayatında aşırı yüklenme, düzensizlik ve bütçe planlamasında yaşanan dalgalanmalar."
        },
        3: {
            "name": "Üçlüsü", "eng": "3 of",
            "concept": "Ortak üretim, kutlama ve büyüme",
            "up_desc": "emeklerinizin meyve vermeye başladığı bir dönem. Çevrenizle bir araya gelerek başarılarınızı kutlayabilirsiniz.",
            "rev_desc": "planların aksadığını, grup içinde anlaşmazlıklar çıktığını veya motivasyon kaybı yaşadığınızı gösterir.",
            "love_up": "Sosyal ortamlarda mutluluk verici buluşmalar, arkadaş grupları içinde kutlamalar ve uyumlu aşk.",
            "love_rev": "İlişkiye üçüncü kişilerin müdahale etmesi veya arkadaş gruplarında dedikodular.",
            "car_up": "Ekip çalışmasında büyük başarı, yeteneklerinizi sergileme ve projelerin büyüme aşamasına geçmesi.",
            "car_rev": "Takım çalışmasında uyumsuzluk, projelerin ilerlememesi ve organizasyon eksikliği."
        },
        4: {
            "name": "Dörtlüsü", "eng": "4 of",
            "concept": "İstikrar, duraklama ve içe dönme",
            "up_desc": "mevcut durumunuzu koruma, istikrar ve güvende olma isteği ön planda. Dinlenmek ve içe dönmek için iyi bir zaman.",
            "rev_desc": "duraklama döneminin sıkıcı hale geldiğini, değişim zamanının geldiğini veya kendinizi aşırı korumaya çalıştığınızı gösterir.",
            "love_up": "Güvenli ve huzurlu bir ilişki. İlişkiyi sağlam temellere oturtma veya mevcut durumu koruma.",
            "love_rev": "İlişkide monotonluktan sıkılma veya duygusal olarak kendini tamamen geri çekme.",
            "car_up": "Finansal olarak güvenli bir dönem. İş yerinde mevcut konumu koruma ve sağlam adımlar.",
            "car_rev": "İş hayatında yeniliklere direnmek veya maddi konularda aşırı cimri/temkinli davranmak."
        },
        5: {
            "name": "Beşlisi", "eng": "5 of",
            "concept": "Çatışma, kayıp ve zorluklar",
            "up_desc": "bazı mücadeleler, kayıplar veya anlaşmazlıklarla yüzleşmek zorunda kalabilirsiniz. Hayal kırıklıklarına karşı hazırlıklı olun.",
            "rev_desc": "zor bir dönemin yavaş yavaş geride kaldığını, hatalardan ders çıkarıldığını ve toparlanma sürecini gösterir.",
            "love_up": "Fikir ayrılıkları, küçük tartışmalar veya geçmişteki kırgınlıkların yarattığı üzüntü.",
            "love_rev": "Kırgınlıkların son bulması, partnerle barışma ve aradaki sorunları çözmeye başlama.",
            "car_up": "İş yerinde rekabetin kızışması, maddi kayıplar veya projelerde yaşanan aksaklıklar.",
            "car_rev": "Finansal krizlerin aşılması, iş yerindeki çatışmaların durulması ve yeni planlar yapılması."
        },
        6: {
            "name": "Altılısı", "eng": "6 of",
            "concept": "Uyum, cömertlik ve geçmişe özlem",
            "up_desc": "geçmişten gelen güzel anılar, eski dostlar veya bir yardım eli gündeme gelebilir. Yardımlaşma ve cömertlik zamanı.",
            "rev_desc": "geçmişe aşırı takılıp kaldığınızı, anı yaşayamadığınızı veya cömertliğinizin suistimal edildiğini gösterir.",
            "love_up": "Eski sevgiliden haber gelmesi, nostaljik anlar veya partnerle çocuksu bir neşe paylaşımı.",
            "love_rev": "Geçmişin gölgesinden kurtulamamak, geçmiş ilişkileri şimdiki ilişkiyle kıyaslamak.",
            "car_up": "İş hayatında size destek olacak bir mentor bulma veya geçmiş tecrübelerin meyve vermesi.",
            "car_rev": "İş yerinde eski yöntemlere takılı kalıp çağı yakalayamamak veya maddi yardımların kesilmesi."
        },
        7: {
            "name": "Yedilisi", "eng": "7 of",
            "concept": "Seçimler, strateji ve sabır",
            "up_desc": "önünüzde birden fazla seçenek var. Karar vermeden önce stratejik düşünmeli, sabırlı olmalı ve aldatıcı durumlara dikkat etmelisiniz.",
            "rev_desc": "seçeneklerin netleştiğini, illüzyonların bittiğini veya doğru karar verme cesaretini gösterir.",
            "love_up": "İlişkiye dair kafa karışıklıkları, beklentilerin çokluğu veya hayal dünyasında yaşamak.",
            "love_rev": "Kararsızlığın son bulması, ne istediğini netleştirerek partnerle açıkça konuşmak.",
            "car_up": "Yatırımlar veya iş seçenekleri arasında kararsızlık. Gizli planlar veya stratejik adımlar.",
            "car_rev": "İşteki belirsizliklerin çözülmesi, gerçekçi hedeflere odaklanma ve yalanların ortaya çıkması."
        },
        8: {
            "name": "Sekizlisi", "eng": "8 of",
            "concept": "Çalışma, hız ve kararlılık",
            "up_desc": "hızlı gelişmeler, yoğun bir çalışma dönemi ve kararlılık ön planda. Emeğinizin karşılığını almak için odaklanmalısınız.",
            "rev_desc": "işlerin yavaşladığını, enerjinizin dağıldığını veya plansız hareket ettiğinizi gösterir.",
            "love_up": "İlişkide hızlı gelişmeler, sürpriz mesajlar veya birlikte çıkılacak keyifli bir seyahat.",
            "love_rev": "İlişkide iletişimin yavaşlaması, yanlış anlaşılmalar veya ertelenen buluşmalar.",
            "car_up": "İş hayatında yoğun ve verimli süreç, yeni beceriler kazanma ve projelerin hızlanması.",
            "car_rev": "İşte verimsizlik, odaklanma sorunları ve hedeflere ulaşmakta yaşanan gecikmeler."
        },
        9: {
            "name": "Dokuzlusu", "eng": "9 of",
            "concept": "Olgunluk, başarı veya içsel endişe",
            "up_desc": "kişisel bağımsızlık, olgunluk ve hedeflerinize ulaşmanın verdiği tatmin. Kendinize güvenme zamanı.",
            "rev_desc": "aşırı endişe, uykusuz geceler veya elde ettiğiniz başarının tadını çıkaramama durumunu gösterir.",
            "love_up": "İlişkide kendi ayakları üzerinde durabilme, özgüven ve partnerle kaliteli zaman geçirme.",
            "love_rev": "İlişkiye dair gereksiz kuruntular yapmak, kaybetme korkusu veya yalnız hissetmek.",
            "car_up": "Finansal bağımsızlık, iş hayatında zirveye yaklaşmak ve yatırımlardan kâr etmek.",
            "car_rev": "Maddi konularda aşırı kaygı yaşamak, iş stresi yüzünden sağlığı ihmal etmek."
        },
        10: {
            "name": "Onlusu", "eng": "10 of",
            "concept": "Tamamlanma, büyük başarı veya ağır yükler",
            "up_desc": "bir sürecin nihai ve mutlu sonu. Ailevi destekler, kalıcı başarılar ve uzun vadeli güvence elde edeceksiniz.",
            "rev_desc": "üzerinizdeki yüklerin çok ağırlaştığını, aile içi gerginlikleri veya tamamlanamayan hedefleri gösterir.",
            "love_up": "Evlilik, aile kurma, uzun vadeli birliktelik ve tam bir duygusal tatmin dönemi.",
            "love_rev": "Aile içi anlaşmazlıklar veya ilişki sorumluluklarının ağır gelmeye başlaması.",
            "car_up": "Kariyerde büyük başarı, maddi refah, emeklilik veya miras gibi kalıcı maddi kazanımlar.",
            "car_rev": "İş hayatında aşırı tükenmişlik hissi, finansal yükler ve beklentilerin gecikmesi."
        },
        11: {
            "name": "Prensi", "eng": "Page of",
            "concept": "Haberci, yeni fikirler ve öğrenme hevesi",
            "up_desc": "size ilham verecek yeni bir haber, fikir veya teklif yolda. Öğrenmeye ve gelişime açık olun.",
            "rev_desc": "ertelenen haberleri, olgunlaşmamış fikirleri veya dedikodulara karşı dikkatli olmanız gerektiğini gösterir.",
            "love_up": "Heyecan verici bir mesaj, flörtöz adımlar veya taze duyguların yeşermesi.",
            "love_rev": "İlişkide çocukça davranışlar, iletişim kopuklukları veya beklenen mesajın gecikmesi.",
            "car_up": "Kariyeriniz için yeni bir eğitim fırsatı, staj veya genç ve dinamik bir fikir geliştirme dönemi.",
            "car_rev": "İş yerinde tecrübesizlikten kaynaklanan hatalar veya ciddiyetsiz yaklaşımlar."
        },
        12: {
            "name": "Şövalyesi", "eng": "Knight of",
            "concept": "Eylem, hareket ve cesaret",
            "up_desc": "hedeflerinize doğru hızla koşuyorsunuz. Cesaretle kararlar alıp harekete geçme ve macera zamanı.",
            "rev_desc": "aceleci davrandığınızı, dürtüsel kararların zarar verebileceğini veya yönünüzü kaybettiğinizi gösterir.",
            "love_up": "Tutkulu ve hızlı bir aşk başlangıcı, partnerin size doğru büyük ve kararlı bir adım atması.",
            "love_rev": "Dürtüsel çıkışlar yüzünden kavgalar, partnerin tutarsız ve kaçamak davranışları.",
            "car_up": "İş hayatında cesur atılımlar, seyahat gerektiren projeler ve rakiplerin önüne geçme.",
            "car_rev": "İş yerinde aceleci kararlarla risk almak, sabırsızlık yüzünden projelerin aksaması."
        },
        13: {
            "name": "Kraliçesi", "eng": "Queen of",
            "concept": "Olgunluk, içsel güç ve cömertlik",
            "up_desc": "duygusal ve zihinsel olarak kendinizi çok güçlü hissettiğiniz bir dönem. Sevecen, bilge ve yapıcı yaklaşımlar sergileyeceksiniz.",
            "rev_desc": "duygusal manipülasyonlara, kıskançlığa veya kontrolcü davranışlara karşı dikkatli olmanızı söyler.",
            "love_up": "Sevgi dolu, besleyici ve şefkatli bir ilişki. Partnerinizin desteğini derinden hissedeceksiniz.",
            "love_rev": "İlişkide aşırı kıskançlık, kısıtlayıcı tavırlar veya partneri aşırı kontrol etmeye çalışmak.",
            "car_up": "İş yerinde liderlik, tecrübelerinizle insanlara yol göstermek ve finansal başarı.",
            "car_rev": "İş hayatında bencil yöneticilerle uğraşmak veya iş-özel hayat dengesini kaybetmek."
        },
        14: {
            "name": "Kralı", "eng": "King of",
            "concept": "Liderlik, güç, otorite ve ustalık",
            "up_desc": "konunuza tam olarak hakimsiniz. Otoritenizi ve liderliğinizi sergileyerek kararlı adımlar atacaksınız. Güven veriyorsunuz.",
            "rev_desc": "baskıcı, inatçı veya gücünü kötüye kullanan figürlere karşı dikkat etmeniz gerektiğini gösterir.",
            "love_up": "Güvenilir, koruyucu, olgun ve ciddi temellere dayanan bir birliktelik.",
            "love_rev": "İlişkide aşırı otoriter tavırlar, inatçılık ve duygusal soğukluk.",
            "car_up": "İş hayatında büyük başarılar, yöneticilik, finansal kontrolü ele alma ve saygınlık kazanma.",
            "car_rev": "İş yerinde baskıcı bir patron veya yanlış yatırımlar yüzünden maddi kayıp riski."
        }
    }

    # Generate 56 Minor Arcana
    for suit_code, suit_data in suits.items():
        for num, num_data in numbers.items():
            card_code = f"{suit_code}{num}"
            card_name = f"{suit_data['tr_name']} {num_data['name']}"
            eng_name = f"{num_data['eng']} {suit_data['tr_name']}s" if num != 11 and num != 12 and num != 13 and num != 14 else f"{num_data['eng']} {suit_data['tr_name']}"
            
            # Formulate descriptions
            up_general = f"{suit_data['tr_name']} {num_data['name']}, {suit_data['theme']} hakkında size rehberlik eder. Bu dönemde {num_data['up_desc']} Unutmayın ki bu kartın enerjisi {suit_data['element']} ile doğrudan ilişkilidir."
            rev_general = f"{suit_data['tr_name']} {num_data['name']} (Ters), {suit_data['theme']} konularında {num_data['rev_desc']} Bu durum {suit_data['element']} enerjisinin bloke olduğunu gösterir."

            card = {
                "code": card_code,
                "name": card_name,
                "englishName": eng_name,
                "type": "minor",
                "suit": suit_data["eng_suit"],
                "upright": {
                    "keywords": [suit_data["tr_name"], num_data["concept"].split(",")[0], "Düz Açılım"],
                    "general": up_general,
                    "love": num_data["love_up"],
                    "career": num_data["car_up"]
                },
                "reversed": {
                    "keywords": [suit_data["tr_name"], "Ters Çevrilmiş", num_data["concept"].split(",")[0]],
                    "general": rev_general,
                    "love": num_data["love_rev"],
                    "career": num_data["car_rev"]
                }
            }
            cards[card_code] = card

    # Write as cards.json
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(base_dir, 'cards.json')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(cards, f, ensure_ascii=False, indent=2)
        
    print(f"Başarıyla oluşturuldu: {output_path} (Toplam {len(cards)} kart)")

if __name__ == "__main__":
    generate_database()
