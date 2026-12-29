import json, os
from pathlib import Path
from urllib.parse import quote
KOK=Path(__file__).resolve().parent
OUT=str(KOK.parent/'site')
URUNLER=KOK/'urunler.json'
SITE='https://hurdakablom.com'
TEL1='0532 559 73 40'; TEL1R='+905325597340'
TEL2='0532 631 39 46'; TEL2R='+905326313946'
WA='905325597340'
MAIL='info@hurdakablom.com'
LINKEDIN='https://www.linkedin.com/in/ahmet-yavuz-4a2300155/'
FACEBOOK='https://www.facebook.com/share/1ZR6UEgzYb/'
INSTAGRAM='https://www.instagram.com/yavuz_metal_kablo_geri_donusum/'
ADR='İkitelli OSB Mah. Atatürk Sanayi Sitesi 16. Sokak No: 464, Başakşehir / İstanbul'
MAPQ='İkitelli OSB Mah. Atatürk Sanayi Sitesi 16. Sokak No:464 Başakşehir İstanbul'

I={
'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
'wa':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5.3-.5c.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 0 1 2.2 12C2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9a9.7 9.7 0 0 1 2.9 6.9c0 5.4-4.4 9.8-9.8 9.8zM20.4 3.6A11.8 11.8 0 0 0 12 0C5.5 0 .2 5.3.2 11.9c0 2.1.5 4.1 1.6 5.9L0 24l6.3-1.7a11.9 11.9 0 0 0 5.7 1.4c6.5 0 11.9-5.3 11.9-11.9 0-3.2-1.2-6.2-3.5-8.2z"/></svg>',
'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
'check':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/></svg>',
'cash':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 12h.01M18 12h.01"/></svg>',
'chart':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-7"/></svg>',
'recycle':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 19H4.8a1.8 1.8 0 0 1-1.6-2.7L7 10"/><path d="M11 19h8.2a1.8 1.8 0 0 0 1.6-2.7L19 13"/><path d="m14 16-3 3 3 3"/><path d="M8.3 13.6 7 10l-3.6 1.3"/><path d="m9.3 5.6 1.1-1.9a1.8 1.8 0 0 1 3.1 0L17.6 10"/><path d="m13.4 10.4 4.2-.4.4-4.2"/></svg>',
'cable':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v4"/><path d="M6 9v4a4 4 0 0 0 4 4h4a4 4 0 0 1 4 4"/><path d="M16 15v-4a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v4"/><path d="M18 10V6"/><path d="M5 4V2M7 4V2"/></svg>',
'gear':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>',
'build':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 20h20"/><path d="M5 20V8l7-5 7 5v12"/><path d="M9 20v-6h6v6"/></svg>',
'truck':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1 3h15v13H1z"/><path d="M16 8h4l3 3v5h-7V8z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>',
'shield':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
'menu':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
'reel':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="2.5"/><path d="M12 2v7.5M12 14.5V22M2 12h7.5M14.5 12H22"/></svg>',
'linkedin':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>',
'instagram':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
'facebook':'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.68.24 2.68.24v2.97h-1.51c-1.49 0-1.96.93-1.96 1.89v2.25h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg>',
'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
}

NAV=[('index.html','Ana Sayfa'),('hakkimizda.html','Hakkımızda'),('hurda-kablo-fiyatlari.html','Hurda Fiyatları'),('ahsap-makara-alimi.html','Ahşap Makara'),('hurdaci-bolgeleri.html','Hurdacı Bölgeleri'),('iletisim.html','İletişim')]

ISTANBUL=['Adalar','Arnavutköy','Ataşehir','Avcılar','Bağcılar','Bahçelievler','Bakırköy','Başakşehir','Bayrampaşa','Beşiktaş','Beykoz','Beylikdüzü','Beyoğlu','Büyükçekmece','Çatalca','Çekmeköy','Esenler','Esenyurt','Eyüpsultan','Fatih','Gaziosmanpaşa','Güngören','Kadıköy','Kağıthane','Kartal','Küçükçekmece','Maltepe','Pendik','Sancaktepe','Sarıyer','Silivri','Sultanbeyli','Sultangazi','Şile','Şişli','Tuzla','Ümraniye','Üsküdar','Zeytinburnu']
AVRUPA={'Arnavutköy','Avcılar','Bağcılar','Bahçelievler','Bakırköy','Başakşehir','Bayrampaşa','Beşiktaş','Beylikdüzü','Beyoğlu','Büyükçekmece','Çatalca','Esenler','Esenyurt','Eyüpsultan','Fatih','Gaziosmanpaşa','Güngören','Kağıthane','Küçükçekmece','Sarıyer','Silivri','Sultangazi','Şişli','Zeytinburnu'}
ILLER=['Adana','Adıyaman','Afyonkarahisar','Ağrı','Aksaray','Amasya','Ankara','Antalya','Ardahan','Artvin','Aydın','Balıkesir','Bartın','Batman','Bayburt','Bilecik','Bingöl','Bitlis','Bolu','Burdur','Bursa','Çanakkale','Çankırı','Çorum','Denizli','Diyarbakır','Düzce','Edirne','Elazığ','Erzincan','Erzurum','Eskişehir','Gaziantep','Giresun','Gümüşhane','Hakkari','Hatay','Iğdır','Isparta','İstanbul','İzmir','Kahramanmaraş','Karabük','Karaman','Kars','Kastamonu','Kayseri','Kilis','Kırıkkale','Kırklareli','Kırşehir','Kocaeli','Konya','Kütahya','Malatya','Manisa','Mardin','Mersin','Muğla','Muş','Nevşehir','Niğde','Ordu','Osmaniye','Rize','Sakarya','Samsun','Siirt','Sinop','Sivas','Şanlıurfa','Şırnak','Tekirdağ','Tokat','Trabzon','Tunceli','Uşak','Van','Yalova','Yozgat','Zonguldak']
assert len(ISTANBUL)==39 and len(ILLER)==81

FAQ=[
('Hurda kablo fiyatları nasıl belirleniyor?','Alış ve satışlarımız Londra Metal Borsası (LME) bazındadır. Fiyat; kablonun türüne, içindeki bakır oranına (randıman) ve günün döviz kuruna göre belirlenir. Güncel fiyat için bizi arayabilir ya da WhatsApp\'tan yazabilirsiniz.'),
('Ödemeyi nasıl yapıyorsunuz?','Hurda alımlarımızın tamamı peşin ödeme ile yapılır.'),
('Az miktarda hurda kablo da alıyor musunuz?','Evet. Alımlarımızı tonaj gözetmeksizin yapıyoruz; az ya da çok, her miktar için bizi arayabilirsiniz.'),
('Hangi bölgelerden hurda alıyorsunuz?','İstanbul\'un 39 ilçesinin tamamından ve Türkiye\'nin her ilinden hurda kablo alımı yapıyoruz.'),
('Hangi tür kabloları alıyorsunuz?','Soyulmuş ve soyulmamış bakır kablo, enerji ve tesisat kabloları, NYY ve antigron, data ve telefon kabloları, alüminyum kablo dahil her çeşit kablo hurdasını alıyoruz. Bunun yanında bakır, sarı ve alüminyum hurda da alıyoruz.'),
('Ahşap kablo makarası da alıyor musunuz?','Evet. Kablo projelerinden ve şantiyelerden çıkan boş ahşap kablo makaralarını her ebatta alıyoruz. Fiyat; makaranın çapına, durumuna ve adedine göre belirlenir.'),
('Hızlı fiyat teklifi nasıl alırım?','Hurdanızın fotoğrafını ve yaklaşık miktarını WhatsApp üzerinden gönderin, size güncel fiyatla dönüş yapalım.'),
]

TICK=[it['ad'] for g in json.load(open(URUNLER,encoding='utf-8'))['gruplar'] for it in g['kalemler']]+['Ahşap kablo makarası']
TICKH=''.join(f'<span class="t-item"><b>{t}</b><small>alınır</small></span>' for t in TICK)
def head(title,desc,path,extra=''):
    canon=SITE+'/'+('' if path=='index.html' else path)
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="Yavuz Metal">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta name="theme-color" content="#122d36">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/outfit-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
{extra}</head>
<body>
<a class="skip" href="#icerik">İçeriğe geç</a>
<div class="ticker" aria-label="Güncel hurda alım fiyatları">
<span class="t-label"><i></i>LME ve döviz</span>
<div class="t-view"><div class="t-track" aria-hidden="true"></div></div>
<a class="t-link" href="tel:{TEL1R}">{I['phone'].replace('aria-hidden','width="16" height="16" aria-hidden')} Güncel fiyat için arayın</a>
</div>
<header class="site"><div class="wrap">
<a class="brand" href="index.html" aria-label="Yavuz Metal ana sayfa"><img src="assets/img/logo.svg" alt="Yavuz Metal - Kablo İşleme Sanayi" width="432" height="202"></a>
<button class="menu-btn" aria-label="Menü" aria-expanded="false" aria-controls="menu">{I['menu']}</button>
<nav class="main" id="menu" aria-label="Ana menü"><ul>
{''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==path else ""}>{t}</a></li>' for h,t in NAV)}
</ul></nav>
<a class="btn btn-g hcall" href="tel:{TEL1R}">{I['phone']} Hemen Ara</a>
</div></header>
<main id="icerik">
'''

def foot():
    return f'''</main>
<section class="cta"><div class="wrap">
<div><h2>Hurda kablonuz mu var?</h2><p>Fotoğrafını gönderin, güncel LME fiyatıyla hemen teklif verelim. Ödeme peşin.</p></div>
<div class="btns"><a class="btn btn-n" href="https://wa.me/{WA}" rel="noopener" target="_blank">{I['wa']} WhatsApp'tan yazın</a><a class="btn btn-o" href="tel:{TEL1R}">{I['phone']} {TEL1}</a></div>
</div></section>
<footer class="site">
<div class="wrap">
<div><img class="logo" src="assets/img/logo-white.svg" alt="Yavuz Metal" width="432" height="202" loading="lazy">
<p>Yavuz Metal, 1999'dan bu yana hurda kablo alım satımı ve geri dönüşümü yapan bir İstanbul firmasıdır. Alış ve satışlarımız LME bazındadır.</p></div>
<div><h3>Sayfalar</h3><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul></div>
<div><h3>Hurda fiyatları</h3><ul>
<li><a href="hurda-kablo-fiyatlari.html">Hurda kablo fiyatları</a></li>
<li><a href="hurda-kablo-fiyatlari.html">Soyulmuş bakır kablo</a></li>
<li><a href="hurda-bakir-kablo-alimi.html">Hurda bakır kablo alımı</a></li>
<li><a href="hurda-aluminyum-kablo-alimi.html">Hurda alüminyum kablo alımı</a></li>
<li><a href="ahsap-makara-alimi.html">Ahşap makara alımı</a></li>
</ul></div>
<div><h3>İletişim</h3><ul>
<li>{ADR}</li>
<li><a href="tel:{TEL1R}">{TEL1}</a></li>
<li><a href="tel:{TEL2R}">{TEL2}</a></li>
<li><a href="mailto:{MAIL}">{MAIL}</a></li>
</ul>
<div class="socials"><a class="social" href="{LINKEDIN}" rel="noopener" target="_blank" aria-label="Yavuz Metal LinkedIn">{I['linkedin']} LinkedIn</a><a class="social ig" href="{INSTAGRAM}" rel="noopener" target="_blank" aria-label="Yavuz Metal Instagram">{I['instagram']} Instagram</a></div></div>
</div>
<div class="copy"><div class="wrap"><span>© <span data-year>2026</span> Yavuz Metal. Tüm hakları saklıdır.</span><span><a href="kvkk.html">KVKK aydınlatma metni</a></span></div></div>
</footer>
<div class="float">
<a class="wa" href="https://wa.me/{WA}" rel="noopener" target="_blank" aria-label="WhatsApp ile yazın">{I['wa']}</a>
<a class="tel" href="tel:{TEL1R}" aria-label="Telefonla arayın">{I['phone']}</a>
</div>
<script src="assets/js/main.js" defer></script>
<script src="assets/js/piyasa.js" defer></script>
</body>
</html>
'''


GALERI=[('v1','Tır yükü kablo alımı','Video','v'),('tir','Tır yükü enerji kablosu','Gerçek alım'),('v2','Damperli kamyonla teslimat','Video','v'),('v3','Sahadan vinçle yükleme','Video','v'),('v4','Şantiye kablo alımı','Video','v'),('kalin-kesit','Kalın kesit bakır kablo','Bakır'),('pano-kablosu','Hurda bakır pano kablosu','Bakır'),('solar-dc','Solar DC bakır kablo','Bakır'),('fe180','FE 180 bakır kablo','Bakır'),('al-orta-gerilim','Alüminyum orta gerilim kablo','Alüminyum'),('zayif-akim','Bakır zayıf akım kablo','Bakır'),('alpek','Hurda alüminyum Alpek kablo','Alüminyum'),('al-tek-damar','Hurda alüminyum tek damar AG kablo','Alüminyum'),('lama-bakir','Pano imalat atığı lama bakır','Bakır'),('al-kalin-kesit','Alüminyum kalın kesit kablo','Alüminyum')]
def galfig(k,t,d,tip='f'):
    if tip=='v': m=f'<video src="assets/video/alim-{k}.mp4" poster="assets/video/alim-{k}.webp" muted loop playsinline preload="none" width="540" height="960" aria-label="{t}, Yavuz Metal gerçek alım videosu"></video>'
    else: m=f'<img src="assets/img/alim-{k}.webp" alt="{t}, Yavuz Metal gerçek alım fotoğrafı" width="640" height="800" loading="lazy">'
    return f'<figure>{m}<figcaption><b>{t}</b><span>{d}</span></figcaption></figure>'
def galeri(baslik=True):
    h='<div class="sec-head"><span class="kicker">Gerçek alımlarımızdan</span><h2>Sahadan son alımlarımız</h2><p class="lead">Fabrikadan şantiyeye, güneş enerjisi santralinden enerji hattına; farklı projelerden yaptığımız bakır ve alüminyum kablo alımlarından bazıları.</p></div>' if baslik else ''
    return h+'<div class="gal-wrap"><button class="g-nav prev" type="button" aria-label="Önceki fotoğraflar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button><div class="gal" tabindex="0" aria-label="Gerçek alım fotoğraf ve videoları, yana kaydırın">'+''.join(galfig(*g) for g in GALERI)+'</div><button class="g-nav next" type="button" aria-label="Sonraki fotoğraflar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button></div>'

TESIS=[(1,'Granül bakır','Kırma ve ayrıştırma hattından çıkan saf bakır granül'),
 (2,'Kablo kesimi','Kalın kesit kablolar kırma öncesi kesiliyor'),
 (3,'Kırma hattı','Hurda kablo makineye besleniyor, metal ve plastik ayrılıyor'),
 (4,'Tesisimiz','İkitelli OSB\'deki tesisimizden genel görünüm'),
 (5,'Kablodan granüle','Toplanan kablolar ayrıştırılıp granül hale getiriliyor')]
def tesis(baslik=True):
    h='<div class="sec-head c"><span class="kicker">Tesisimizden</span><h2>Kablo hurdası burada değere dönüşüyor</h2><p class="lead">İkitelli OSB\'deki tesisimizde hurda kabloları yakmadan, kırma makineleriyle ayrıştırıyoruz. İşte sahadan birkaç kare.</p></div>' if baslik else ''
    return h+'<div class="vids" tabindex="0" aria-label="Tesis videoları, yana kaydırın">'+''.join(f'<figure><video src="assets/video/tesis-{k}.mp4" poster="assets/video/tesis-{k}.webp" muted loop playsinline preload="none" width="540" height="960" aria-label="{t}"></video><figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for k,t,d in TESIS)+'</div>'

def jsonld(obj): return '<script type="application/ld+json">'+json.dumps(obj,ensure_ascii=False)+'</script>\n'

BIZ={"@context":"https://schema.org","@type":"RecyclingCenter","name":"Yavuz Metal","alternateName":["Yavuz Metal Kablo İşleme Sanayi","Yavuz Metal Hurda Kablo","Yavuz Metal Kablo Geri Dönüşüm"],
 "description":"Hurda kablo alım satım ve geri dönüşüm firması. Ahşap kablo makarası alımı. Alış ve satışlar LME bazındadır.",
 "url":SITE+"/","logo":SITE+"/assets/img/logo.svg","image":SITE+"/assets/img/og.png","email":MAIL,"telephone":[TEL1R,TEL2R],
 "foundingDate":"1999","sameAs":[LINKEDIN,INSTAGRAM],
 "address":{"@type":"PostalAddress","streetAddress":"İkitelli OSB Mah. Atatürk Sanayi Sitesi 16. Sokak No: 464","addressLocality":"Başakşehir","addressRegion":"İstanbul","addressCountry":"TR"},
 "areaServed":[{"@type":"Country","name":"Türkiye"},{"@type":"City","name":"İstanbul"}],
 "paymentAccepted":"Nakit, Havale/EFT"}

DATA=json.load(open(URUNLER,encoding='utf-8'))
MARKET='<div class="market" data-market><p class="mk-load">Piyasa verileri yükleniyor…</p></div>'
def hlink(n): return 'hurda-aluminyum-kablo-alimi.html' if 'lüminyum' in n else ('ahsap-makara-alimi.html' if 'makara' in n else 'hurda-bakir-kablo-alimi.html')
def price_block(mode):
    if mode!='all': return MARKET
    names=[it['ad'] for g in DATA['gruplar'] for it in g['kalemler']]+['Ahşap kablo makarası']
    return MARKET+'<div class="chiplist"><h2>Aldığımız hurdalar</h2><ul>'+''.join(f'<li><a href="{hlink(n)}">{n}</a></li>' for n in names)+'</ul><p class="pnote">Metal fiyatları gün içinde değiştiği için alım fiyatımızı telefon ya da WhatsApp üzerinden, o günün LME fiyatı ve kuruna göre veriyoruz.</p></div>'

CALC=f'''<aside class="calc" aria-label="Fiyat teklifi alın">
<h3>Güncel fiyat için</h3>
<p style="color:#b9cbc7;margin:0">Hurdanızın fotoğrafını ve yaklaşık miktarını gönderin, o günün fiyatıyla hemen dönüş yapalım.</p>
<a class="btn btn-g" href="https://wa.me/{WA}" rel="noopener" target="_blank">{I['wa']} WhatsApp'tan fiyat al</a>
<a class="btn btn-o" style="color:#fff" href="tel:{TEL1R}">{I['phone']} {TEL1}</a>
<a class="btn btn-o" style="color:#fff" href="tel:{TEL2R}">{I['phone']} {TEL2}</a>
</aside>'''

HERO_ART='''<svg viewBox="0 0 520 440" role="img" aria-label="Bakır kablo kesiti çizimi">
<defs>
<radialGradient id="cu" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#f6c08f"/><stop offset=".55" stop-color="#d0803f"/><stop offset="1" stop-color="#8f4c1e"/></radialGradient>
<linearGradient id="sh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#21495a"/><stop offset="1" stop-color="#0d232b"/></linearGradient>
</defs>
<g transform="translate(250 210)">
<circle r="200" fill="url(#sh)"/>
<circle r="200" fill="none" stroke="#69b04a" stroke-width="3" stroke-dasharray="2 10" opacity=".7"/>
<g id="core">
 <circle cx="-72" cy="-50" r="70" fill="#69b04a"/><circle cx="-72" cy="-50" r="54" fill="url(#cu)"/>
 <circle cx="78" cy="-44" r="70" fill="#e9eef0"/><circle cx="78" cy="-44" r="54" fill="url(#cu)"/>
 <circle cx="0" cy="80" r="70" fill="#3b8fcb"/><circle cx="0" cy="80" r="54" fill="url(#cu)"/>
</g>
<g fill="none" stroke="#7a3d14" stroke-width="1.4" opacity=".55">
 <circle cx="-72" cy="-50" r="18"/><circle cx="-72" cy="-50" r="36"/>
 <circle cx="78" cy="-44" r="18"/><circle cx="78" cy="-44" r="36"/>
 <circle cx="0" cy="80" r="18"/><circle cx="0" cy="80" r="36"/>
</g>
</g>
</svg>'''

def stats():
    return '''<div class="wrap"><div class="stats">
<div><b>1999</b><p>yılından beri sektörde</p></div>
<div><b>LME</b><p>bazında şeffaf fiyat</p></div>
<div><b>81<span> il</span></b><p>Türkiye genelinde alım</p></div>
<div><b>Peşin</b><p>ödeme, tonaj gözetmeksizin</p></div>
</div></div>'''

# ---------- index ----------
faqld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
WEBSITE={"@context":"https://schema.org","@type":"WebSite","name":"Yavuz Metal","alternateName":["Yavuz Metal Hurda Kablo","hurdakablom.com"],"url":SITE+"/"}
idx=head('Yavuz Metal | Hurda Kablo Alımı ve Güncel Hurda Kablo Fiyatları','Yavuz Metal 1999\'dan beri hurda kablo alım satım ve geri dönüşüm yapıyor. LME bazlı güncel hurda kablo fiyatları, ahşap makara alımı, peşin ödeme, İstanbul ve tüm Türkiye\'den alım.','index.html',jsonld(BIZ)+jsonld(WEBSITE)+jsonld(faqld))
idx+=f'''<section class="slider" aria-roledescription="carousel" aria-label="Yavuz Metal tanıtım">
<div class="slides">
<div class="slide is-active" aria-roledescription="slide" aria-label="1 / 3">
<picture><source media="(max-width:700px)" srcset="assets/img/slide-kablo-800.webp"><img src="assets/img/slide-kablo.webp" alt="Bakır iletkenli hurda kablo kesiti" width="1600" height="901" fetchpriority="high"></picture>
<div class="wrap s-text"><span class="kicker">1999'dan beri hurda kablo alım satım</span>
<h1>Hurda kablonuz <em>değerinde</em>, peşin ödemeyle alınır</h1>
<p>Alış ve satışlarımız Londra Metal Borsası (LME) bazındadır. Tonaj gözetmeksizin alım yapıyoruz.</p>
<div class="btns"><a class="btn btn-g" href="https://wa.me/{WA}" rel="noopener" target="_blank">{I['wa']} WhatsApp'tan teklif al</a><a class="btn btn-o" href="#fiyat">Güncel fiyatlar</a></div></div>
</div>
<div class="slide" aria-roledescription="slide" aria-label="2 / 3" aria-hidden="true">
<picture><source media="(max-width:700px)" srcset="assets/img/slide-makara-800.webp"><img src="assets/img/slide-makara.webp" alt="Sahada bekleyen ahşap kablo makaraları" width="1600" height="900" loading="lazy"></picture>
<div class="wrap s-text"><span class="kicker">Ahşap makara alımı</span>
<h2 class="h1">Boş kablo makaralarınızı <em>nakde</em> çevirin</h2>
<p>Her ebatta, sağlam ya da hasarlı ahşap kablo makarasını alıyoruz.</p>
<div class="btns"><a class="btn btn-g" href="ahsap-makara-alimi.html">Detaylı bilgi</a></div></div>
</div>
<div class="slide" aria-roledescription="slide" aria-label="3 / 3" aria-hidden="true">
<picture><source media="(max-width:700px)" srcset="assets/img/slide-solar-800.webp"><img src="assets/img/slide-solar.webp" alt="Güneş enerjisi santralinden sökülen solar DC kablolar" width="1600" height="900" loading="lazy"></picture>
<div class="wrap s-text"><span class="kicker">İstanbul ve tüm Türkiye</span>
<h2 class="h1">Güvenilir geri dönüşüm <em>ortağınız</em></h2>
<p>Şantiyeden fabrikaya, güneş enerjisi santralinden trafo merkezine; İstanbul'un 39 ilçesinden ve Türkiye'nin 81 ilinden hurda alımı yapıyoruz.</p>
<div class="btns"><a class="btn btn-g" href="iletisim.html">Bize ulaşın</a></div></div>
</div>
</div>
<button class="s-nav prev" type="button" aria-label="Önceki"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button>
<button class="s-nav next" type="button" aria-label="Sonraki"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button>
<div class="s-dots" role="tablist" aria-label="Slayt seç"><button type="button" aria-label="1. slayt" aria-current="true"></button><button type="button" aria-label="2. slayt"></button><button type="button" aria-label="3. slayt"></button></div>
</section>
<section class="svc-wrap"><div class="wrap"><div class="svc">
<div class="svc-i"><img src="assets/img/kart-kablo.webp" alt="Hurda kablo" width="240" height="240"><h3>Kablo alımı</h3><a class="btn btn-n" href="hurda-kablo-fiyatlari.html">Detaylı bilgi</a></div>
<div class="svc-i"><img src="assets/img/kart-makara.webp" alt="Ahşap kablo makarası" width="240" height="240"><h3>Ahşap makara alımı</h3><a class="btn btn-n" href="ahsap-makara-alimi.html">Detaylı bilgi</a></div>
<div class="svc-i"><img src="assets/img/kart-bakir.webp" alt="Pano imalat atığı lama bakır" width="240" height="240"><h3>Bakır alımı</h3><a class="btn btn-n" href="hurda-kablo-fiyatlari.html#bakir">Detaylı bilgi</a></div>
</div></div></section>
<div class="home-stats">{stats()}</div>

<section class="sec" id="fiyat"><div class="wrap">
<div class="sec-head"><span class="kicker">Aldığımız hurdalar</span><h2>Hurda kablo ve metal alımı</h2>
<p class="lead">Aşağıdaki hurdaların hepsini alıyoruz. Alım fiyatlarımız aşağıdaki LME fiyatları ve günün döviz kuru bazında belirlenir. Güncel fiyat için bizi arayın ya da WhatsApp'tan yazın.</p></div>
<div class="price-wrap">{price_block('tabs')}{CALC}</div>
<p style="margin-top:4px"><a href="hurda-kablo-fiyatlari.html">Aldığımız tüm hurdaları görün →</a></p>
</div></section>

<section class="sec soft"><div class="wrap g2">
<div class="about-art"><img src="assets/img/logo-white.svg" alt="" width="432" height="202" loading="lazy"><div class="yr"><b>27+</b>yıllık tecrübe</div></div>
<div><span class="kicker">Hakkımızda</span><h2>Kablo geri dönüşümünde ilk firmalardan biri</h2>
<p>Yavuz Metal, 1999 yılından bu yana atık kabloların yakılarak elde edilen dönüşümünü, çevreci ve teknolojik kırma makineleriyle ayrıştırmaya başlayan ilk firmalardandır.</p>
<p>Birçok inşaat ve elektrik projesinde rol alarak geri dönüşüm sektörüne ciddi katkı sağladık.</p>
<ul class="check"><li>Profesyonel kadro ile değerinde alım garantisi</li><li>Hurda alımlarında peşin ödeme</li><li>Sürekli müşterilerimize kesintisiz hammadde tedariki</li></ul>
<a class="btn btn-n" href="hakkimizda.html">Bizi tanıyın</a></div>
</div></section>

<section class="sec dark"><div class="wrap">{tesis()}</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head c"><span class="kicker">Hizmetlerimiz</span><h2>Kablo hurdasında uçtan uca hizmet</h2>
<p class="lead">Her çeşit kablo hurdasının sökülmesi, toplanması, ayrıştırılması ve geri dönüşümü. Bunun yanında ahşap kablo makarası da alıyoruz.</p></div>
<div class="g3">
<div class="card"><div class="ic">{I['cable']}</div><h3>Hurda kablo alımı</h3><p>Soyulmuş, soyulmamış, enerji, data ve alüminyum dahil her çeşit kablo hurdası. <a href="hurda-bakir-kablo-alimi.html">Bakır kablo</a> · <a href="hurda-aluminyum-kablo-alimi.html">Alüminyum kablo</a></p></div>
<div class="card"><div class="ic">{I['build']}</div><h3>Söküm ve toplama</h3><p>İnşaat, şantiye ve elektrik projelerinden çıkan kabloların sökülmesi ve toplanması.</p></div>
<div class="card"><div class="ic">{I['gear']}</div><h3>Ayrıştırma</h3><p>Yakma yerine çevreci kırma makineleriyle bakır ve plastiğin ayrıştırılması.</p></div>
<div class="card"><div class="ic">{I['recycle']}</div><h3>Geri dönüşüm</h3><p>Ayrıştırılan metallerin yeniden hammadde olarak ekonomiye kazandırılması.</p></div>
<div class="card"><div class="ic">{I['reel']}</div><h3>Ahşap makara alımı</h3><p>Kablo projelerinden çıkan boş ahşap kablo makaralarını her ebatta alıyoruz.</p></div>
<div class="card"><div class="ic">{I['truck']}</div><h3>Düzenli tedarik</h3><p>Sürekli çalıştığımız müşterilere, piyasa iniş çıkışlarında bile hammadde sıkıntısı yaşatmayız.</p></div>
</div></div></section>

<section class="sec soft"><div class="wrap">{galeri()}</div></section>

<section class="sec dark"><div class="wrap">
<div class="sec-head"><span class="kicker">Nasıl çalışıyoruz</span><h2>Dört adımda hurdanız paraya dönüşür</h2></div>
<ol class="steps">
<li><h3>Bize ulaşın</h3><p>Telefonla arayın ya da hurdanızın fotoğrafını WhatsApp'tan gönderin.</p></li>
<li><h3>Fiyatı belirleyelim</h3><p>Kablonun türü ve randımanına göre güncel LME fiyatı üzerinden teklif verelim.</p></li>
<li><h3>Tartım</h3><p>Hurdanız tartılır ve kesin tutar sizinle birlikte belirlenir.</p></li>
<li><h3>Peşin ödeme</h3><p>Tonaj ne olursa olsun ödemeniz peşin yapılır.</p></li>
</ol></div></section>

<section class="sec"><div class="wrap g2">
<div><span class="kicker">Ahşap makara alımı</span><h2>Boş kablo makaranız da değerinde alınır</h2>
<p class="lead">Kablo hurdasının yanında, projelerden ve şantiyelerden çıkan boş ahşap kablo makaralarını da alıyoruz.</p>
<ul class="check"><li>Küçükten büyüğe her ebatta makara</li><li>Sağlam ya da hasarlı makara</li><li>Tek adetten toplu alıma kadar</li></ul>
<div class="btns"><a class="btn btn-n" href="ahsap-makara-alimi.html">Ahşap makara alımı</a><a class="btn btn-g" href="https://wa.me/{WA}?text={quote('Merhaba, ahşap makara satmak istiyorum.')}" rel="noopener" target="_blank">{I['wa']} Fotoğraf gönderin</a></div></div>
<figure class="photo"><picture><source type="image/webp" srcset="assets/img/ahsap-makara-700.webp 700w, assets/img/ahsap-makara-1200.webp 1200w" sizes="(max-width:900px) 92vw, 560px"><img src="assets/img/ahsap-makara.jpg" alt="Sahada bekleyen ahşap kablo makaraları" width="1200" height="1225" loading="lazy"></picture></figure>
</div></section>

<section class="sec soft"><div class="wrap g2">
<div><span class="kicker">Hurdacı bölgeleri</span><h2>İstanbul'un her ilçesinden, Türkiye'nin her ilinden alım</h2>
<p class="lead">Başakşehir İkitelli OSB'deki tesisimizden İstanbul'un 39 ilçesinin tamamına ve Türkiye'nin 81 iline hizmet veriyoruz.</p>
<a class="btn btn-n" href="hurdaci-bolgeleri.html">Bölgeleri görün</a></div>
<div><div class="side-tag">İstanbul'da hizmet verdiğimiz bazı ilçeler</div>
<ul class="districts">{''.join(f'<li>{d}</li>' for d in ['Başakşehir','Küçükçekmece','Esenyurt','Bağcılar','Arnavutköy','Avcılar','Sultangazi','Bahçelievler','Ümraniye','Pendik','Tuzla','Kadıköy'])}<li><a href="hurdaci-bolgeleri.html">+27 ilçe daha</a></li></ul></div>
</div></section>

<section class="sec"><div class="wrap g2" style="align-items:start">
<div><span class="kicker">Sıkça sorulan sorular</span><h2>Merak edilenler</h2><p class="lead">Aklınıza takılan başka bir şey varsa bizi arayın.</p>
<a class="btn btn-g" href="tel:{TEL1R}">{I['phone']} {TEL1}</a></div>
<div class="faq">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)}</div>
</div></section>
'''+foot()
open(f'{OUT}/index.html','w',encoding='utf-8').write(idx)

# ---------- hakkimizda ----------
def phero(crumb,h1,lead,img=None):
    bg=f'<img class="phero-bg" src="assets/img/{img}-1200.webp" alt="" width="1200" height="800" fetchpriority="high">' if img else ''
    return f'''<section class="phero{' has-img' if img else ''}">{bg}<div class="wrap"><nav class="crumb" aria-label="Konum"><a href="index.html">Ana Sayfa</a> / {crumb}</nav><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'''
bc=lambda name,path: jsonld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana Sayfa","item":SITE+"/"},{"@type":"ListItem","position":2,"name":name,"item":SITE+"/"+path}]})

h=head('Hakkımızda | Yavuz Metal Hurda Kablo Geri Dönüşüm','1999\'dan beri hurda kablo alım satım ve geri dönüşümü yapan Yavuz Metal\'i tanıyın. LME bazlı ticaret, çevreci ayrıştırma ve peşin ödeme.','hakkimizda.html',jsonld(BIZ)+bc('Hakkımızda','hakkimizda.html'))
h+=phero('Hakkımızda','Yavuz Metal hakkında',img='kablo-kesit',lead='Yavuz Metal, hurda kablo alım satım ve geri dönüşüm firmasıdır. Hurda alış ve satışlarımız Londra Metal Borsası (LME) bazındadır.')
h+=stats()
h+=f'''<section class="sec"><div class="wrap g2" style="align-items:start">
<div><span class="kicker">Hikayemiz</span><h2>Yakmak yerine ayrıştırmayı seçtik</h2>
<p>Yavuz Metal 1999 yılından bu yana atık kabloların yakılarak elde edilen dönüşümünü, çevreci ve teknolojik kırma makineleriyle ayrıştırmaya başlayan ilk firmalardandır.</p>
<p>2006 yılında ortaklarından ayrılan firmamız, her çeşit kablo hurdasının sökülmesi, toplanması, ayrıştırılması ve geri dönüşümünü yapmaktadır.</p>
<p>Yavuz Metal birçok inşaat ve elektrik projesinde rol alarak geri dönüşüm sektörüne ciddi oranda katkı sağlamıştır.</p></div>
<ol class="tl">
<li><b>1999</b>Atık kabloları yakmak yerine kırma makineleriyle ayrıştırmaya başlayan ilk firmalardan biri olduk.</li>
<li><b>2006</b>Ortaklarımızdan ayrılarak bugünkü Yavuz Metal yapısına kavuştuk.</li>
<li><b>Bugün</b>İkitelli OSB'deki tesisimizden İstanbul'un tüm ilçelerine ve Türkiye'nin 81 iline hizmet veriyoruz.</li>
</ol>
</div></section>
<section class="sec soft"><div class="wrap">{tesis()}</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head c"><span class="kicker">Neden Yavuz Metal</span><h2>Çalışma prensiplerimiz</h2></div>
<div class="g4">
<div class="card"><div class="ic">{I['cash']}</div><h3>Peşin ödeme</h3><p>Hurda alımlarımız tonaj gözetmeksizin peşin ödeme ile yapılır.</p></div>
<div class="card"><div class="ic">{I['shield']}</div><h3>Değerinde alım</h3><p>Profesyonel kadromuzla hurdalarınızı değerinde alma garantisi veririz.</p></div>
<div class="card"><div class="ic">{I['truck']}</div><h3>Kesintisiz tedarik</h3><p>Sürekli müşterilerimize, piyasa iniş çıkışlarında bile hammadde sıkıntısı yaşatmayız.</p></div>
<div class="card"><div class="ic">{I['chart']}</div><h3>Güncel fiyat</h3><p>İşlemleriniz en uygun ve en güncel metal fiyatları üzerinden yapılır.</p></div>
</div></div></section>
'''+foot()
open(f'{OUT}/hakkimizda.html','w',encoding='utf-8').write(h)

# ---------- fiyatlar ----------
h=head('Hurda Kablo Fiyatları (Güncel) | Bakır ve Alüminyum Hurda | Yavuz Metal','Hurda kablo fiyatları: soyulmuş bakır kablo, FE 180, solar DC, NYY, alüminyum Alpek ve orta gerilim kablo, lama bakır. LME bazında güncel fiyat için hemen arayın.','hurda-kablo-fiyatlari.html',bc('Hurda Fiyatları','hurda-kablo-fiyatlari.html'))
h+=phero('Hurda Fiyatları','Hurda kablo fiyatları ve aldığımız hurdalar','Bakır, alüminyum ve kablo hurdasında LME bazında, günün piyasasına göre fiyat veriyoruz. Güncel fiyat için bizi arayın ya da WhatsApp\'tan yazın.')
h+=f'''<section class="sec"><div class="wrap price-wrap">
<div>{price_block('all')}</div>
<div class="stick">{CALC}</div>
</div></section>
<section class="sec"><div class="wrap">{galeri()}</div></section>
<section class="sec soft"><div class="wrap g2" style="align-items:start">
<div><h2>Hurda kablo fiyatı nasıl hesaplanır?</h2>
<p>Kablo hurdasının değeri, içindeki metalin miktarına bağlıdır. Bu orana <b>randıman</b> denir. Örneğin soyulmuş bakır kablo neredeyse tamamen bakırdır, data kablosunda ise bakır oranı düşüktür.</p>
<p>Fiyatı üç şey belirler: Londra Metal Borsası'ndaki (LME) bakır veya alüminyum fiyatı, kablonun randımanı ve günün dolar kuru. Kesin fiyat, hurdanız görülüp tartıldıktan sonra verilir.</p></div>
<ul class="check" style="margin-top:0">
<li>Hurdanızı türüne göre ayırırsanız daha yüksek fiyat alırsınız.</li>
<li>Temiz ve yabancı maddeden arındırılmış kablo daha değerlidir.</li>
<li>Fotoğraf gönderirseniz size önceden net bir fiyat aralığı söyleyebiliriz.</li>
</ul></div></section>
<section class="sec"><div class="wrap"><p style="text-align:center">Detaylı bilgi: <a href="hurda-bakir-kablo-alimi.html">Hurda bakır kablo alımı</a> · <a href="hurda-aluminyum-kablo-alimi.html">Hurda alüminyum kablo alımı</a> · <a href="ahsap-makara-alimi.html">Ahşap makara alımı</a></p></div></section>
'''+foot()
open(f'{OUT}/hurda-kablo-fiyatlari.html','w',encoding='utf-8').write(h)

# ---------- bolgeler ----------
h=head('Hurdacı Bölgeleri | İstanbul\'un Tüm İlçeleri ve 81 İlden Hurda Kablo Alımı','Yavuz Metal İstanbul\'un 39 ilçesinin tamamından ve Türkiye\'nin 81 ilinden hurda kablo alımı yapar. Başakşehir, Esenyurt, Küçükçekmece, Pendik, Tuzla ve diğer ilçelerde hurdacı.','hurdaci-bolgeleri.html',bc('Hurdacı Bölgeleri','hurdaci-bolgeleri.html'))
h+=phero('Hurdacı Bölgeleri','Hurdacı bölgelerimiz',img='ahsap-makara',lead='İstanbul\'un 39 ilçesinin tamamından ve Türkiye\'nin 81 ilinden hurda kablo alımı yapıyoruz. Nerede olursanız olun bizi arayın.')
h+=f'''<section class="sec"><div class="wrap">
<div class="sec-head"><span class="kicker">İstanbul</span><h2>İstanbul'un tüm ilçelerinde hurdacı</h2>
<p class="lead">Başakşehir İkitelli OSB'deki tesisimizden Avrupa ve Anadolu yakasındaki 39 ilçenin tamamından hurda kablo, bakır ve alüminyum hurda alıyoruz.</p></div>
<div class="side-tag">Avrupa Yakası</div>
<ul class="districts">{''.join(f'<li>{d} hurdacı</li>' for d in ISTANBUL if d in AVRUPA)}</ul>
<div class="side-tag">Anadolu Yakası</div>
<ul class="districts">{''.join(f'<li>{d} hurdacı</li>' for d in ISTANBUL if d not in AVRUPA)}</ul>
</div></section>
<section class="sec soft"><div class="wrap">
<div class="sec-head"><span class="kicker">Türkiye geneli</span><h2>Türkiye'nin 81 ilinden hurda kablo alımı</h2>
<p class="lead">Şantiye, fabrika, trafo ve elektrik projelerinden çıkan kablo hurdası için her ilden bize ulaşabilirsiniz. Miktar ve konumu bildirin, size en uygun alım planını çıkaralım.</p></div>
<ul class="districts">{''.join(f'<li>{d}</li>' for d in ILLER)}</ul>
</div></section>
'''+foot()
open(f'{OUT}/hurdaci-bolgeleri.html','w',encoding='utf-8').write(h)

# ---------- iletisim ----------
SUREC=[('Talebinizi bize iletin','Hurdanın türünü, yaklaşık miktarını ve bulunduğu il / ilçeyi paylaşın.'),
('Malzemeyi inceleyelim','Fotoğraf üzerinden ya da yerinde; malzemenin cinsi, kalitesi ve durumu değerlendirilir.'),
('Teklifinizi alın','Güncel LME ve döviz kuruna göre size açık ve net bir fiyat sunulur.'),
('Alımı planlayalım','Teklif onaylandığında yükleme, nakliye ve teslim günü birlikte planlanır.')]
TURLER=['Hurda kablo','Soyulmuş bakır kablo','Bakır hurda','Sarı (pirinç) hurda','Alüminyum hurda','Ahşap makara','Diğer']
h=head('İletişim | Yavuz Metal Hurda Kablo Alımı - Başakşehir İstanbul','Yavuz Metal iletişim: İkitelli OSB Atatürk Sanayi Sitesi, Başakşehir İstanbul. Telefon 0532 559 73 40, 0532 631 39 46, info@hurdakablom.com. Formdan teklif isteyin.','iletisim.html',jsonld(BIZ)+bc('İletişim','iletisim.html'))
h+=phero('İletişim','Bize ulaşın','Hurda kablonuz ya da ahşap makaranız için fiyat almak veya tesisimizi ziyaret etmek için aşağıdaki kanallardan bize ulaşabilirsiniz.',img='ahsap-makara')
h+=f'''<section class="sec"><div class="wrap contact-grid">
<div class="cinfo">
<div class="citem"><div class="ic">{I['pin']}</div><div><b>Adres</b><span>{ADR}</span></div></div>
<div class="citem"><div class="ic">{I['phone']}</div><div><b>Telefon</b><a href="tel:{TEL1R}">{TEL1}</a><br><a href="tel:{TEL2R}">{TEL2}</a></div></div>
<div class="citem"><div class="ic">{I['wa']}</div><div><b>WhatsApp</b><a href="https://wa.me/{WA}" rel="noopener" target="_blank">{TEL1}</a></div></div>
<div class="citem"><div class="ic">{I['mail']}</div><div><b>E-posta</b><a href="mailto:{MAIL}">{MAIL}</a></div></div>
<div class="citem"><div class="ic">{I['linkedin']}</div><div><b>LinkedIn</b><a href="{LINKEDIN}" rel="noopener" target="_blank">Ahmet Yavuz</a></div></div>
<div class="citem"><div class="ic">{I['instagram']}</div><div><b>Instagram</b><a href="{INSTAGRAM}" rel="noopener" target="_blank">@yavuz_metal_kablo_geri_donusum</a></div></div>
</div>

<form class="cform" id="form" action="api/iletisim.php" method="post" enctype="multipart/form-data" novalidate>
<h2>Bize yazın</h2>
<p class="muted">Formu doldurun, en kısa sürede size dönüş yapalım. Fotoğraf eklerseniz ön değerlendirme hızlanır.</p>
<div class="frow">
<div><label for="f-ad">Ad soyad *</label><input id="f-ad" name="ad" required maxlength="80" autocomplete="name"></div>
<div><label for="f-tel">Telefon *</label><input id="f-tel" name="telefon" type="tel" required maxlength="20" autocomplete="tel" inputmode="tel"></div>
</div>
<div class="frow">
<div><label for="f-mail">E-posta</label><input id="f-mail" name="eposta" type="email" maxlength="120" autocomplete="email"></div>
<div><label for="f-yer">İl / ilçe *</label><input id="f-yer" name="konum" required maxlength="80" placeholder="Ör. İstanbul / Esenyurt"></div>
</div>
<div class="frow">
<div><label for="f-tur">Hurda türü</label><select id="f-tur" name="tur">{''.join(f'<option>{t}</option>' for t in TURLER)}</select></div>
<div><label for="f-mik">Yaklaşık miktar</label><input id="f-mik" name="miktar" maxlength="40" placeholder="Ör. 500 kg ya da 10 makara"></div>
</div>
<label for="f-msg">Mesajınız</label><textarea id="f-msg" name="mesaj" rows="4" maxlength="2000"></textarea>
<label for="f-foto">Fotoğraf (en fazla 3 adet, JPG / PNG, her biri en çok 5 MB)</label>
<input id="f-foto" name="foto[]" type="file" accept="image/jpeg,image/png,image/webp" multiple>
<div class="hp" aria-hidden="true"><label for="f-web">Web sitesi</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
<input type="hidden" name="t" id="f-t" value="">
<label class="kvkk"><input type="checkbox" name="kvkk" value="1" required> <span><a href="kvkk.html" target="_blank">KVKK aydınlatma metnini</a> okudum, bilgilerimin bana dönüş yapılması için kullanılmasını kabul ediyorum. *</span></label>
<button class="btn btn-g" type="submit">{I['mail']} Gönder</button>
<p class="fstatus" role="status" aria-live="polite"></p>
</form>
</div></section>

<section class="sec soft"><div class="wrap">
<div class="sec-head"><span class="kicker">Değerlendirme süreci</span><h2>Talebiniz nasıl değerlendirilir?</h2>
<p class="lead">Hurda alımlarımız dört adımda ilerler: talebin alınması, malzemenin incelenmesi, fiyatlandırma ve alımın planlanması.</p></div>
<ol class="eval">{''.join(f'<li><span class="no">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(SUREC))}</ol>
<p class="evnote">{I['check']} <span><b>Ön değerlendirme için</b> hurdanın fotoğrafı, yaklaşık miktarı ve il / ilçe bilgisi yeterlidir.</span></p>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><span class="kicker">Konum</span><h2>Tesisimiz haritada</h2><p class="lead">{ADR}</p></div>
<div class="map" id="harita" data-src="https://www.google.com/maps?q={quote(MAPQ)}&amp;z=16&amp;output=embed">
<div class="map-ph">
<svg class="map-bg" viewBox="0 0 800 440" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="800" height="440" fill="#e8eee9"/><g stroke="#fff" stroke-width="14" fill="none"><path d="M-20 300 C200 260 380 330 820 250"/><path d="M180 -20 L260 460"/><path d="M520 -20 C500 160 560 300 540 460"/></g><g stroke="#fff" stroke-width="6" fill="none"><path d="M-20 120 L820 160"/><path d="M80 -20 L120 460"/><path d="M380 -20 L400 460"/><path d="M660 -20 L700 460"/><path d="M-20 400 L820 380"/></g><g fill="#d6e5d3"><rect x="280" y="40" width="80" height="90" rx="6"/><rect x="580" y="190" width="70" height="40" rx="6"/><rect x="130" y="180" width="40" height="70" rx="6"/></g></svg>
<div class="map-card"><div class="pin">{I['pin']}</div><b>Yavuz Metal</b><span>{ADR}</span>
<div class="btns"><button class="btn btn-n" type="button" id="harita-ac">Haritayı göster</button><a class="btn btn-o" href="https://www.google.com/maps/search/?api=1&amp;query={quote(MAPQ)}" rel="noopener" target="_blank">Google Haritalar'da aç</a></div></div>
</div></div>
<p style="margin-top:18px"><a class="btn btn-g" href="https://www.google.com/maps/dir/?api=1&amp;destination={quote(MAPQ)}" rel="noopener" target="_blank">{I['pin']} Yol tarifi al</a></p>
</div></section>
'''+foot()
open(f'{OUT}/iletisim.html','w',encoding='utf-8').write(h)

# ---------- ahsap makara ----------
MFAQ=[('Ahşap makara alıyor musunuz?','Evet. Yavuz Metal olarak boş ahşap kablo makaralarını her ebatta alıyoruz. Küçük çaplı makaradan büyük enerji kablosu makarasına kadar fotoğrafını gönderdiğiniz her makarayı değerlendiriyoruz.'),
 ('Kırık ya da hasarlı makara alıyor musunuz?','Evet. Sağlam makaraların yanında tamir gerektiren, kenarı kırılmış ya da yıpranmış ahşap makaraları da alıyoruz. Fiyat makaranın durumuna göre belirlenir.'),
 ('Ahşap makara fiyatı nasıl belirlenir?','Makara fiyatı; çapına, sağlamlığına ve adedine göre belirlenir. Makaranın fotoğrafını, yaklaşık çapını ve adedini WhatsApp\'tan gönderdiğinizde size net fiyat veriyoruz.'),
 ('Hangi şehirlerden makara alıyorsunuz?','İstanbul\'un tüm ilçelerinden ve Türkiye\'nin 81 ilinden ahşap makara alımı yapıyoruz. Alım günü ve nakliye sizinle birlikte planlanır.'),
 ('Tek makara da alıyor musunuz?','Evet. Tek adet makaradan şantiye ya da depo dolusu toplu alıma kadar her miktarda alım yapıyoruz.'),
 ('Makaranın yanında hurda kablo da alıyor musunuz?','Evet. Yavuz Metal 1999\'dan beri hurda kablo alımı yapıyor. Makaranızla birlikte artan bakır ve alüminyum kabloları da LME bazlı fiyatla, peşin ödemeyle alıyoruz.')]
MSERVIS={"@context":"https://schema.org","@type":"Service","name":"Ahşap makara alımı","serviceType":"Ahşap kablo makarası alımı","description":"Boş, sağlam ya da hasarlı ahşap kablo makaralarının her ebatta alımı. İstanbul ve Türkiye geneli.","provider":{"@type":"RecyclingCenter","name":"Yavuz Metal","url":SITE+"/","telephone":TEL1R},"areaServed":[{"@type":"Country","name":"Türkiye"},{"@type":"City","name":"İstanbul"}],"url":SITE+"/ahsap-makara-alimi.html"}
MFAQLD={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in MFAQ]}
h=head('Ahşap Makara Alımı İstanbul | Kablo Makarası Alan Yerler | Yavuz Metal','Ahşap makara alımı: boş, sağlam ya da hasarlı ahşap kablo makaralarını her ebatta alıyoruz. İstanbul ve 81 ilden alım, hızlı teklif. Fotoğraf gönderin, hemen fiyat verelim.','ahsap-makara-alimi.html',jsonld(BIZ)+jsonld(MSERVIS)+jsonld(MFAQLD)+bc('Ahşap Makara Alımı','ahsap-makara-alimi.html'))
h+=phero('Ahşap Makara Alımı','Ahşap makara alımı','Kablo projelerinden, şantiyelerden ve depolardan çıkan boş ahşap kablo makaralarını her ebatta alıyoruz.',img='ahsap-makara')
h+=f'''<section class="sec"><div class="wrap g2">
<figure class="photo"><picture><source type="image/webp" srcset="assets/img/ahsap-makara-700.webp 700w, assets/img/ahsap-makara-1200.webp 1200w" sizes="(max-width:900px) 92vw, 560px"><img src="assets/img/ahsap-makara.jpg" alt="Sahada bekleyen büyük ahşap kablo makaraları" width="1200" height="1225" loading="lazy"></picture></figure>
<div><span class="kicker">Makaranız boşta kalmasın</span><h2>Boş makaralarınızı nakde çevirin</h2>
<p>Kablo çekimi bittikten sonra sahada ya da depoda kalan ahşap makaralar hem yer kaplar hem de zamanla çürür. Yavuz Metal olarak bu makaraları alıyor, yeniden kullanıma ya da geri dönüşüme kazandırıyoruz.</p>
<ul class="check"><li>Küçükten büyüğe her çapta ahşap makara</li><li>Sağlam, tamir gerektiren ya da hasarlı makara</li><li>Tek adetten toplu alıma kadar</li><li>İstanbul'un tüm ilçeleri ve Türkiye'nin 81 ili</li></ul>
<p>Fiyat; makaranın çapına, durumuna ve adedine göre belirlenir. Makaranızın fotoğrafını ve adedini gönderin, size hemen dönüş yapalım.</p>
<div class="btns"><a class="btn btn-g" href="https://wa.me/{WA}?text={quote('Merhaba, ahşap makara satmak istiyorum.')}" rel="noopener" target="_blank">{I['wa']} WhatsApp'tan fotoğraf gönderin</a><a class="btn btn-o" href="tel:{TEL1R}">{I['phone']} {TEL1}</a></div>
</div></div></section>
<section class="sec soft"><div class="wrap">
<div class="sec-head"><span class="kicker">Nasıl ilerliyoruz</span><h2>Makara alım süreci</h2></div>
<ol class="eval">{''.join(f'<li><span class="no">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate([('Fotoğraf ve adet','Makaraların fotoğrafını, yaklaşık çapını ve adedini gönderin.'),('Değerlendirme','Makaraların ebadı ve durumu incelenir.'),('Teklif','Size adet bazında net bir fiyat sunulur.'),('Teslim alım','Onayınızla birlikte alım günü ve nakliye planlanır.')]))}</ol>
</div></section>
<section class="sec"><div class="wrap g2" style="align-items:start">
<div><span class="kicker">Hangi makaralar</span><h2>Aldığımız ahşap makaralar</h2>
<p>Kablo üreticilerinden, elektrik müteahhitlerinden, şantiyelerden ve depolardan çıkan her tür ahşap makarayı alıyoruz. Tahta makara, hurda makara ya da boş kablo makarası; adı ne olursa olsun bize fotoğrafını göndermeniz yeterli.</p>
<ul class="check"><li>Boş ahşap kablo makarası</li><li>Enerji ve orta gerilim kablosu makaraları</li><li>Tahta makara ve hurda makara</li><li>Küçük, orta ve büyük çaplı makaralar</li><li>Kenarı kırık, tamir gerektiren makaralar</li></ul></div>
<div><span class="kicker">Neden Yavuz Metal</span><h2>Makaranızı neden bize satmalısınız?</h2>
<p>1999\'dan beri kablo sektöründeyiz. Makarayı ve üzerinde kalan kabloyu tek seferde alabildiğimiz için ayrı ayrı alıcı aramanıza gerek kalmaz.</p>
<ul class="check"><li>Hızlı teklif: fotoğrafla aynı gün dönüş</li><li>Tek adetten toplu alıma kadar</li><li>İstanbul\'un tüm ilçeleri ve 81 il</li><li>Makarayla birlikte hurda kablo alımı</li></ul></div>
</div></section>
<section class="sec soft"><div class="wrap">
<div class="sec-head c"><span class="kicker">Sık sorulanlar</span><h2>Ahşap makara alımı hakkında</h2></div>
<div class="faq">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in MFAQ)}</div>
</div></section>
'''+foot()
open(f'{OUT}/ahsap-makara-alimi.html','w',encoding='utf-8').write(h)

# ---------- kvkk ----------
h=head('KVKK Aydınlatma Metni | Yavuz Metal','Yavuz Metal kişisel verilerin korunması ve işlenmesi hakkında aydınlatma metni.','kvkk.html')
h+=phero('KVKK','KVKK aydınlatma metni','6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında bilgilendirme.')
h+=f'''<section class="sec"><div class="wrap prose">
<h2>Veri sorumlusu</h2><p>Kişisel verileriniz, veri sorumlusu sıfatıyla Yavuz Metal ({ADR}) tarafından aşağıda açıklanan kapsamda işlenir.</p>
<h2>Hangi verileri işliyoruz?</h2><p>İletişim formu, telefon, WhatsApp veya e-posta yoluyla bize ilettiğiniz ad soyad, telefon numarası, e-posta adresi, il / ilçe bilgisi, mesajınız ve gönderdiğiniz fotoğraflar.</p>
<h2>Hangi amaçla işliyoruz?</h2><p>Talebinize dönüş yapmak, hurda ve makara alımı için fiyat teklifi hazırlamak ve alımı planlamak amacıyla.</p>
<h2>Hukuki sebep</h2><p>Verileriniz, Kanun'un 5. maddesindeki bir sözleşmenin kurulması için gerekli olması ve açık rızanız hukuki sebeplerine dayanılarak işlenir.</p>
<h2>Aktarım</h2><p>Verileriniz, yasal zorunluluklar dışında üçüncü kişilerle paylaşılmaz. Form ile gönderilen bilgiler yalnızca firmamızın e-posta adresine iletilir, sitede saklanmaz.</p>
<h2>Haklarınız</h2><p>Kanun'un 11. maddesi kapsamında verilerinizin işlenip işlenmediğini öğrenme, düzeltilmesini veya silinmesini isteme haklarına sahipsiniz. Taleplerinizi <a href="mailto:{MAIL}">{MAIL}</a> adresine iletebilirsiniz.</p>
</div></section>
'''+foot()
open(f'{OUT}/kvkk.html','w',encoding='utf-8').write(h)

# ---------- 404 ----------
h=head('Sayfa bulunamadı | Yavuz Metal','Aradığınız sayfa bulunamadı.','404.html').replace('content="index,follow"','content="noindex"')
h+=phero('404','Sayfa bulunamadı','Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir.')+'<section class="sec"><div class="wrap"><a class="btn btn-n" href="index.html">Ana sayfaya dön</a></div></section>'+foot()
open(f'{OUT}/404.html','w',encoding='utf-8').write(h)

# ---------- robots / sitemap ----------
open(f'{OUT}/robots.txt','w',encoding='utf-8').write(f'User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /data/kur-cache.json\n\nSitemap: {SITE}/sitemap.xml\n')

# ---------- konu sayfalari (bakir / aluminyum kablo) ----------
def galeri_f(tag, baslik):
    items = [g for g in GALERI if g[2] == tag]
    return f'<div class="sec-head"><span class="kicker">Gerçek alımlarımızdan</span><h2>{baslik}</h2></div>' + '<div class="gal-wrap"><button class="g-nav prev" type="button" aria-label="Önceki fotoğraflar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg></button><div class="gal" tabindex="0" aria-label="Gerçek alım fotoğrafları, yana kaydırın">' + ''.join(galfig(*g) for g in items) + '</div><button class="g-nav next" type="button" aria-label="Sonraki fotoğraflar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg></button></div>'

def konu_sayfa(p):
    servis = {"@context": "https://schema.org", "@type": "Service", "name": p['h1'], "serviceType": p['h1'], "description": p['desc'],
              "provider": {"@type": "RecyclingCenter", "name": "Yavuz Metal", "url": SITE + "/", "telephone": TEL1R},
              "areaServed": [{"@type": "Country", "name": "Türkiye"}, {"@type": "City", "name": "İstanbul"}], "url": SITE + "/" + p['url']}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}
    h = head(p['title'], p['desc'], p['url'], jsonld(BIZ) + jsonld(servis) + jsonld(fq) + bc(p['crumb'], p['url']))
    h += phero(p['crumb'], p['h1'], p['lead'], img='kablo-kesit')
    h += f'''<section class="sec"><div class="wrap g2" style="align-items:start">
<div><span class="kicker">{p['k1']}</span><h2>{p['h2a']}</h2>
{''.join(f'<p>{x}</p>' for x in p['intro'])}
<div class="btns"><a class="btn btn-g" href="https://wa.me/{WA}?text={quote(p['wa'])}" rel="noopener" target="_blank">{I['wa']} WhatsApp'tan fotoğraf gönderin</a><a class="btn btn-o" href="tel:{TEL1R}">{I['phone']} {TEL1}</a></div></div>
<div><h2>{p['h2b']}</h2><ul class="check">{''.join(f'<li>{x}</li>' for x in p['liste'])}</ul></div>
</div></section>
<section class="sec soft"><div class="wrap price-wrap">
<div><span class="kicker">Fiyat nasıl belirlenir</span><h2>{p['h2c']}</h2>
{''.join(f'<p>{x}</p>' for x in p['fiyat'])}
{MARKET}</div>
<div class="stick">{CALC}</div>
</div></section>
<section class="sec"><div class="wrap">{galeri_f(p['tag'], p['galbaslik'])}</div></section>
<section class="sec soft"><div class="wrap">
<div class="sec-head"><span class="kicker">Nasıl ilerliyoruz</span><h2>Alım süreci</h2></div>
<ol class="eval">{''.join(f'<li><span class="no">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate([('Fotoğraf ve miktar','Kablonun fotoğrafını ve yaklaşık miktarını WhatsApp\'tan ya da telefonla iletin.'),('Ön fiyat','Kablonun türü ve randımanına göre, günün LME fiyatı ve kuruyla size ön fiyat verilir.'),('Tartım','Hurda tesisimizde ya da yerinde tartılır, kesin fiyat netleşir.'),('Peşin ödeme','Tonaj gözetmeksizin ödemeniz peşin yapılır.')]))}</ol>
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head c"><span class="kicker">Sık sorulanlar</span><h2>{p['faqbaslik']}</h2></div>
<div class="faq">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in p['faq'])}</div>
<p style="text-align:center;margin-top:28px">Diğer hurdalar için: {' · '.join(f'<a href="{u}">{t}</a>' for u,t in p['linkler'])}</p>
</div></section>
''' + foot()
    open(f"{OUT}/{p['url']}", 'w').write(h)

KONU = [
 dict(url='hurda-bakir-kablo-alimi.html', crumb='Hurda Bakır Kablo', tag='Bakır',
  title='Hurda Bakır Kablo Alımı | Bakır Kablo Hurda Fiyatı | Yavuz Metal',
  desc='Hurda bakır kablo alımı: soyulmuş, soyulmamış, NYY, FE 180, solar DC ve pano kablosu. LME bazlı güncel bakır fiyatı, peşin ödeme, İstanbul ve 81 ilden alım.',
  h1='Hurda bakır kablo alımı',
  lead='Soyulmuş ya da soyulmamış, ince ya da kalın kesit; her çeşit hurda bakır kabloyu LME bazlı fiyatla ve peşin ödemeyle alıyoruz.',
  k1='1999\'dan beri', h2a='Bakır kablonuzu değerinde alıyoruz',
  intro=['Yavuz Metal, 1999 yılından bu yana hurda kablo alım satımı yapıyor. Şantiyelerden, fabrikalardan, elektrik müteahhitlerinden ve güneş enerjisi santrallerinden çıkan bakır kabloları alıyor, tesisimizde yakmadan, kırma makineleriyle ayrıştırıyoruz.',
         'Alış fiyatımızı Londra Metal Borsası\'ndaki (LME) günlük bakır fiyatı ve günün dolar kuru üzerinden veriyoruz. Az ya da çok, tonaj gözetmeksizin alım yapıyor, ödemeyi peşin yapıyoruz.'],
  wa='Merhaba, hurda bakır kablo satmak istiyorum.',
  h2b='Aldığımız bakır kablolar',
  liste=['Soyulmuş bakır kablo', 'Soyulmamış / karışık bakır kablo', 'NYY ve antigron enerji kablosu', 'Kalın kesit bakır kablo', 'FE 180 yangına dayanıklı kablo', 'Solar DC bakır kablo', 'Pano ve tesisat kablosu', 'Data, telefon ve zayıf akım kablosu', 'Lama bakır, bara ve bobin teli'],
  h2c='Bakır kablo hurda fiyatı nasıl belirlenir?',
  fiyat=['Hurda bakır kablonun fiyatını belirleyen en önemli şey <b>randımandır</b>, yani kablonun içindeki bakır oranı. Soyulmuş bakır kablo neredeyse tamamen bakırdır ve en yüksek fiyatı alır. Kalın kesitli enerji kablolarının randımanı yüksek, ince data ve telefon kablolarınınki düşüktür.',
         'Randımanın yanında LME bakır fiyatı ve dolar kuru da fiyatı günden güne değiştirir. Bu yüzden kilo fiyatını sabit yazmıyor, o günün piyasasına göre veriyoruz. Aşağıda günlük LME fiyatlarını görebilirsiniz.'],
  galbaslik='Son bakır kablo alımlarımız',
  faqbaslik='Hurda bakır kablo hakkında',
  faq=[('Hurda bakır kablo alıyor musunuz?', 'Evet. Soyulmuş, soyulmamış, enerji, tesisat, FE 180, solar DC, pano ve data kablosu dahil her çeşit hurda bakır kabloyu alıyoruz.'),
       ('Bakır kablo hurda fiyatı ne kadar?', 'Fiyat; kablonun bakır oranına (randıman), günün LME bakır fiyatına ve dolar kuruna göre değişir. Kablonuzun fotoğrafını WhatsApp\'tan gönderirseniz o günün fiyatını hemen söyleriz.'),
       ('Soyulmamış kablo mu, soyulmuş kablo mu daha değerli?', 'Soyulmuş bakır kablonun kilo fiyatı daha yüksektir, çünkü içinde neredeyse yalnızca bakır vardır. Ancak kabloyu soymanıza gerek yok; soyulmamış kabloyu da alıyor, tesisimizde makineyle ayrıştırıyoruz.'),
       ('Kabloları yakıyor musunuz?', 'Hayır. 1999\'dan beri kabloları yakmak yerine çevreci kırma makineleriyle ayrıştırıyoruz. Böylece hem bakır hem plastik geri kazanılıyor.'),
       ('Ödemeyi ne zaman yapıyorsunuz?', 'Tartım yapılıp miktar netleştikten sonra ödemeyi tonaj gözetmeksizin peşin yapıyoruz.'),
       ('Hangi şehirlerden bakır kablo alıyorsunuz?', 'İstanbul\'un tüm ilçelerinden ve Türkiye\'nin 81 ilinden hurda bakır kablo alıyoruz. Tesisimiz İkitelli OSB, Başakşehir\'dedir.')],
  linkler=[('hurda-aluminyum-kablo-alimi.html', 'Hurda alüminyum kablo alımı'), ('hurda-kablo-fiyatlari.html', 'Hurda kablo fiyatları'), ('ahsap-makara-alimi.html', 'Ahşap makara alımı')]),
 dict(url='hurda-aluminyum-kablo-alimi.html', crumb='Hurda Alüminyum Kablo', tag='Alüminyum',
  title='Hurda Alüminyum Kablo Alımı | Alüminyum Kablo Hurda Fiyatı | Yavuz Metal',
  desc='Hurda alüminyum kablo alımı: orta gerilim, Alpek, tek damar AG ve kalın kesit alüminyum kablo. LME bazlı fiyat, peşin ödeme, İstanbul ve 81 ilden alım.',
  h1='Hurda alüminyum kablo alımı',
  lead='Orta gerilim, Alpek, tek damar ve kalın kesit; her çeşit hurda alüminyum kabloyu LME bazlı fiyatla ve peşin ödemeyle alıyoruz.',
  k1='1999\'dan beri', h2a='Alüminyum kablonuz boşta kalmasın',
  intro=['Enerji hatlarından, trafo ve dağıtım projelerinden, şantiyelerden çıkan alüminyum kablolar çoğu zaman depoda yer kaplar. Yavuz Metal olarak bu kabloları alıyor, tesisimizde yakmadan, kırma makineleriyle ayrıştırıp geri dönüşüme kazandırıyoruz.',
         'Alış fiyatımızı Londra Metal Borsası\'ndaki (LME) günlük alüminyum fiyatı ve günün dolar kuru üzerinden veriyoruz. Tek seferlik küçük miktardan tır yüküne kadar alım yapıyor, ödemeyi peşin yapıyoruz.'],
  wa='Merhaba, hurda alüminyum kablo satmak istiyorum.',
  h2b='Aldığımız alüminyum kablolar',
  liste=['Alüminyum orta gerilim kablo', 'Hurda alüminyum Alpek (havai hat) kablo', 'Tek damar alüminyum AG kablo', 'Kalın kesit alüminyum kablo', 'Karışık alüminyum kablo', 'Alüminyum profil, sac ve döküm hurdası'],
  h2c='Alüminyum kablo hurda fiyatı nasıl belirlenir?',
  fiyat=['Alüminyum kablonun değeri içindeki alüminyum oranına bağlıdır. Kılıfı ince, kesiti kalın kablolarda alüminyum oranı yüksektir. Orta gerilim kablolarında ise yalıtım katmanları daha kalın olduğu için oran kablonun tipine göre değişir.',
         'Bunun yanında LME alüminyum fiyatı ve dolar kuru fiyatı her gün değiştirir. Bu yüzden kilo fiyatını sabit yazmıyor, o günün piyasasına göre veriyoruz. Aşağıda günlük LME fiyatlarını görebilirsiniz.'],
  galbaslik='Son alüminyum kablo alımlarımız',
  faqbaslik='Hurda alüminyum kablo hakkında',
  faq=[('Hurda alüminyum kablo alıyor musunuz?', 'Evet. Orta gerilim, Alpek, tek damar AG ve kalın kesit dahil her çeşit hurda alüminyum kabloyu alıyoruz.'),
       ('Alüminyum kablo hurda fiyatı ne kadar?', 'Fiyat; kablonun alüminyum oranına, günün LME alüminyum fiyatına ve dolar kuruna göre değişir. Fotoğraf gönderirseniz o günün fiyatını hemen söyleriz.'),
       ('Orta gerilim kablosu alıyor musunuz?', 'Evet. Alüminyum orta gerilim kablolarını, üzerindeki yalıtım katmanlarıyla birlikte alıyor ve tesisimizde ayrıştırıyoruz.'),
       ('Alüminyum ve bakır kabloyu ayırmam gerekir mi?', 'Ayırırsanız daha iyi fiyat alırsınız, ama zorunlu değil. Karışık getirilen kabloları da tartıp türüne göre fiyatlandırıyoruz.'),
       ('Ödemeyi ne zaman yapıyorsunuz?', 'Tartım yapılıp miktar netleştikten sonra ödemeyi tonaj gözetmeksizin peşin yapıyoruz.'),
       ('Hangi şehirlerden alüminyum kablo alıyorsunuz?', 'İstanbul\'un tüm ilçelerinden ve Türkiye\'nin 81 ilinden hurda alüminyum kablo alıyoruz. Tesisimiz İkitelli OSB, Başakşehir\'dedir.')],
  linkler=[('hurda-bakir-kablo-alimi.html', 'Hurda bakır kablo alımı'), ('hurda-kablo-fiyatlari.html', 'Hurda kablo fiyatları'), ('ahsap-makara-alimi.html', 'Ahşap makara alımı')]),
]
for _p in KONU: konu_sayfa(_p)

urls=['', 'hurda-kablo-fiyatlari.html','hurda-bakir-kablo-alimi.html','hurda-aluminyum-kablo-alimi.html','ahsap-makara-alimi.html','kvkk.html','hakkimizda.html','hurdaci-bolgeleri.html','iletisim.html']
open(f'{OUT}/sitemap.xml','w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}/{u}</loc><lastmod>2026-12-12</lastmod><changefreq>{"daily" if "fiyat" in u or u=="" else "monthly"}</changefreq></url>\n' for u in urls)+'</urlset>\n')
print('ok')
