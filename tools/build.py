"""Builds the English pages (site root) and Chinese pages (/zh/). Run: python3 tools/build.py"""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE="https://kelwyncw.github.io"
import re as _re
STAR_D=_re.search(r' d="([^"]+)"',open(os.path.join(ROOT,"assets/img/okl-star.svg")).read()).group(1)
def star_block(label):
    return f'''<div class="hero-star" id="hero-star" role="img" aria-label="{label}">
    <svg viewBox="0 -40 160 160" aria-hidden="true"><defs><filter id="okl-grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 14 -8.6" result="holes"/><feComposite in="SourceGraphic" in2="holes" operator="out"/></filter></defs>
    <g id="hero-star-rot" style="transform-origin:80px 40px"><path d="{STAR_D}" fill="#1a1a1a" filter="url(#okl-grain)"/></g></svg>
  </div>'''
PAGES=["home.html","projects.html","about.html","podcast.html","daily-reset-tarot.html","contact.html"]
import time as _t
V=str(int(_t.time()))

S={
'en':dict(lang="en",nav=[("projects.html","Projects"),("about.html","About"),("contact.html","Contact")],
  cta="Get in touch",switch=("中","zh"),signoff="Made on the outskirts.",loc="London"),
'zh':dict(lang="zh-Hant",nav=[("projects.html","項目"),("about.html","關於"),("contact.html","聯絡")],
  cta="聯絡我們",switch=("EN","en"),signoff="Made on the outskirts.",loc="倫敦"),
}
def head(L,page,title,desc,cur):
    s=S[L]; r="" if L=="en" else "../"
    other = ("zh/" if L=="en" else "../")+page
    nav="".join(f'<a href="{h}"{" aria-current=\"page\"" if l==cur else ""}>{l}</a>' for h,l in s["nav"])
    zhfont='&family=Chiron+GoRound+TC:wght@400;500;700' if L=='zh' else ''
    url=SITE+"/"+("" if L=="en" else "zh/")+page
    alt_en=SITE+"/"+page; alt_zh=SITE+"/zh/"+page
    return f'''<!doctype html>
<html lang="{s["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/social.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="zh-Hant" href="{alt_zh}">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="512x512" href="{r}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600&family=Unbounded:wght@700{zhfont}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/okl.css?v={V}">
</head>
<body data-root="{r}">
<header class="bar"><div class="wrap">
  <a class="bar__home" href="home.html" aria-label="Outskirt Kids Lab"><img class="sig" src="{r}assets/img/okl-signature.svg" alt="Outskirt Kids Lab"><img class="mini" src="{r}assets/img/okl-mini.svg" alt="OKL"></a>
  <nav aria-label="Main">{nav}</nav>
  <a class="lang" href="{other}" hreflang="{s["switch"][1]}">{s["switch"][0]}</a>
  <a class="btn btn--yellow" href="contact.html">{s["cta"]}</a>
</div></header>
<main>
'''
def foot(L):
    s=S[L]; r="" if L=="en" else "../"
    return f'''</main>
<footer><div class="wrap">
  <p class="signoff">{s["signoff"]} <img src="{r}assets/img/okl-star.svg" alt=""></p>
  <div class="foot"><span class="code muted">© <span id="year">2026</span> Outskirt Kids Lab · {s["loc"]}</span><span class="code" id="socials"></span></div>
</div></footer>
<script src="{r}assets/js/config.js?v={V}"></script>
<script src="{r}assets/js/site.js?v={V}"></script>
</body>
</html>
'''
def div(L,kind="star"): return f'<div class="wrap"><img class="divider" src="{"" if L=="en" else "../"}assets/img/okl-divider-{kind}.svg" alt=""></div>'

C={'en':{},'zh':{}}
# ---------- INDEX
C['en']['home.html']=("Outskirt Kids Lab — Made on the outskirts.","An independent London project hub for podcasts, YouTube, apps and events. Made on the outskirts.","",lambda L:f'''
<div class="hero-home"><canvas class="grain" id="grain" aria-hidden="true"></canvas><div class="wrap hero hero--home">
  <div class="hero__text">
  <p class="code">Outskirt Kids Lab · London · Project hub</p>
  <h1>Outskirt<br>Kids Lab</h1>
  <p class="lead">An independent project hub for podcasts, YouTube, apps and events. Made on the outskirts.</p>
  <div class="hero__cta"><a class="btn btn--yellow" href="projects.html">See the projects</a><a class="btn" href="about.html">About the lab</a></div>
  </div>
  {star_block("Outskirt Kids Lab star — drag to spin")}
  <p class="code muted hero-hint">Drag the star ↻</p>
</div></div>
''')
C['zh']['home.html']=("Outskirt Kids Lab — Made on the outskirts.","倫敦獨立項目平台：Podcast、YouTube、應用程式及活動。Made on the outskirts.","",lambda L:f'''
<div class="hero-home"><canvas class="grain" id="grain" aria-hidden="true"></canvas><div class="wrap hero hero--home">
  <div class="hero__text">
  <p class="code">Outskirt Kids Lab · 倫敦 · 項目平台</p>
  <h1>Outskirt<br>Kids Lab</h1>
  <p class="lead">一個獨立項目平台，涵蓋 Podcast、YouTube、應用程式及活動。Made on the outskirts.</p>
  <div class="hero__cta"><a class="btn btn--yellow" href="projects.html">瀏覽項目</a><a class="btn" href="about.html">關於我們</a></div>
  </div>
  {star_block("Outskirt Kids Lab 星星 — 拖動即可旋轉")}
  <p class="code muted hero-hint">拖動星星即可旋轉 ↻</p>
</div></div>
''')

def projects(L):
    z=L=='zh'
    return f'''
<div class="wrap page-head">
  <p class="code">{"項目" if z else "Projects"}</p>
  <h1>{"進行中的實驗" if z else "What's on"}</h1>
  <p class="lead">{"每個項目都是一次實驗：有編號、有狀態、有日期。" if z else "Every project is an experiment. It gets a number, a status and a date."}</p>
</div>
<section class="tight-top"><div class="wrap"><div class="grid" id="project-cards"></div></div></section>
{div(L,"line")}
<section><div class="wrap">
  <div class="head"><h2>{"實驗紀錄" if z else "The lab log"}</h2></div>
  <table class="log"><thead><tr><th class="code">{"編號" if z else "Code"}</th><th class="code">{"項目" if z else "Project"}</th><th class="code">{"類型" if z else "Kind"}</th><th class="code">{"狀態" if z else "Status"}</th><th class="code">{"日期" if z else "Date"}</th></tr></thead><tbody id="lab-log"></tbody></table>
</div></section>
'''
C['en']['projects.html']=("Projects — Outskirt Kids Lab","Every Outskirt Kids Lab project: podcasts, YouTube, apps and events.","Projects",projects)
C['zh']['projects.html']=("項目 — Outskirt Kids Lab","Outskirt Kids Lab 所有項目：Podcast、YouTube、應用程式及活動。","項目",projects)

def about(L):
    z=L=='zh'
    return f'''
<div class="wrap page-head">
  <p class="code">{"關於" if z else "About"}</p>
  <h1>{"關於我們" if z else "About the lab"}</h1>
  <p class="lead">{"我們從邊緣出發：城市的邊緣，也是各個領域的邊緣。藝術、科學與商業，共處一室。" if z else "We start from the outskirts: of the city, and of every discipline. Art, science and business, in the same room."}</p>
</div>
{div(L)}
<section><div class="wrap narrow">
  <p class="body-lg">{"Outskirt Kids Lab 是一個以倫敦為基地的項目平台，專門孕育難以歸類的項目：Podcast、YouTube 頻道、應用程式、活動，以及下一個未知的構想。" if z else "Outskirt Kids Lab is a London-based project hub for ideas that are hard to label: podcasts, YouTube channels, apps, events and whatever comes next."}</p>
  <p class="body-lg">{"以孩子的好奇心，做出成熟的成果。每次實驗都有編號，每個編號都會完成。" if z else "Kids' curiosity, grown-up results. Every experiment gets a number, and every number gets finished."}</p>
  <p class="code muted" style="margin-top:40px">{"創辦人 Kelwyn Chim · 品牌設計師、創意總監" if z else "Founded by Kelwyn Chim · brand designer and creative director"}</p>
  <div class="hero__cta" style="margin-top:48px"><a class="btn btn--yellow" href="projects.html">{"瀏覽項目" if z else "See the projects"}</a><a class="btn" href="contact.html">{"聯絡我們" if z else "Get in touch"}</a></div>
</div></section>
'''
C['en']['about.html']=("About — Outskirt Kids Lab","About Outskirt Kids Lab, an independent London project hub.","About",about)
C['zh']['about.html']=("關於 — Outskirt Kids Lab","關於 Outskirt Kids Lab：倫敦獨立項目平台。","關於",about)
# ---------- PODCAST
def pod(L):
    z=L=='zh'
    return f'''
<div class="wrap project-hero">
  <p class="code">OKL/EXP-001 · Podcast · <span class="sticker" style="margin-left:6px">Soon</span></p>
  <h1 style="margin-top:18px">{"GenZ城市論壇" if z else "GenZ City Forum"}</h1>
  <p class="code muted" style="margin-top:10px">{"GenZ City Forum" if z else "GenZ城市論壇"}</p>
  <p class="lead">{"專為香港及澳門聽眾而設的粵語清談節目。0 prep, 0 chur, 0嬲。" if z else "A Cantonese talk show for listeners in Hong Kong and Macau. 0 prep, 0 pressure, 0 anger."}</p>
  <div class="ticket" style="margin-top:32px">
    <div class="ticket__stub"><span class="code">{"第一集" if z else "Episode 01"}</span><b>{"即將推出" if z else "Coming soon"}</b></div>
    <div class="ticket__go"><a class="btn" href="#listen-on" style="background:#1a1a1a;color:#f3f0e8">{"收聽平台" if z else "Where to listen"}</a><a class="btn" href="contact.html">{"提議話題" if z else "Pitch a topic"}</a></div>
  </div>
</div>
{div(L)}
<section id="listen-on"><div class="wrap">
  <div class="head"><h2>{"收聽" if z else "Listen"}</h2><p class="code muted">{"立即追蹤，新一集推出時會自動出現。" if z else "Follow now — new episodes show up automatically."}</p></div>
  <div class="listen" id="listen"></div>
  <div class="player" id="player"></div>
</div></section>
<section><div class="wrap">
  <h2>{"玩法" if z else "How it works"}</h2>
  <div class="facts">
    <div class="fact"><span class="code muted">01</span><h3>{"開場宣誓" if z else "The oath"}</h3><p>{"每集開首一同承諾：無論談甚麼話題，都不准動氣。" if z else "Every episode opens with a shared promise: whatever the topic, nobody gets angry."}</p></div>
    <div class="fact"><span class="code muted">02</span><h3>{"真心辯論" if z else "The argument"}</h3><p>{"三位主持，一個城市話題，說真心話。粵語進行，沒有劇本。" if z else "Three hosts, one city topic, honest opinions. In Cantonese, with no script."}</p></div>
    <div class="fact"><span class="code muted">03</span><h3>{"AI 判決" if z else "The verdict"}</h3><p>{"節目最後由 AI 為主持評分。最高分者成為 MVP，最低分者負責選定下集話題。" if z else "At the end, AI scores the hosts. The top scorer is MVP; the lowest picks the next topic."}</p></div>
  </div>
</div></section>
'''
C['en']['podcast.html']=("GenZ City Forum — a podcast from Outskirt Kids Lab","A Cantonese talk show for listeners in Hong Kong and Macau. 0 prep, 0 pressure, 0 anger.","Podcast",pod)
C['zh']['podcast.html']=("GenZ城市論壇 — Outskirt Kids Lab podcast","專為香港及澳門聽眾而設的粵語清談節目。0 prep, 0 chur, 0嬲。","Podcast",pod)
# ---------- TAROT

TAROT_LINKS=[
 ("YouTube",{"en":"Today's reading","zh":"今日塔羅"},"https://www.youtube.com/@DailyResetTarot"),
 ("YouTube",{"en":"Sunday Reset: your week ahead","zh":"星期日一週預測"},"https://www.youtube.com/playlist?list=PLPTGCUf97HzI"),
 ("Spotify",{"en":"Weekly Stars podcast","zh":"Weekly Stars Podcast"},"https://open.spotify.com/show/4R14Eyit98D3VgG0cWjmU6"),
 ("Instagram",{"en":"@dailyresettarot","zh":"@dailyresettarot"},"https://www.instagram.com/dailyresettarot"),
 ("TikTok",{"en":"@dailyresettarot","zh":"@dailyresettarot"},"https://tiktok.com/@dailyresettarot"),
 ("Pinterest",{"en":"Boards","zh":"靈感板"},"https://www.pinterest.com/dailyresettarot/"),
 ("Linktree",{"en":"All links","zh":"所有連結"},"https://linktr.ee/dailyresettarot"),
]
TAROT_SPOTIFY="4R14Eyit98D3VgG0cWjmU6"

# generic line icons (not brand logos) — 24px, stroke = currentColor
ICON={
 "YouTube":'<path d="M9 7.5v9l7.5-4.5z" fill="currentColor" stroke="none"/><rect x="2.5" y="4.5" width="19" height="15" rx="4"/>',
 "Spotify":'<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4.5" height="6" rx="1.5"/><rect x="16.5" y="14" width="4.5" height="6" rx="1.5"/>',
 "Instagram":'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/>',
 "TikTok":'<path d="M9 18.5a3 3 0 1 1-3-3"/><path d="M9 18.5V4.5h3.5"/><path d="M12.5 4.5c0 3 2 5 5 5"/>',
 "Pinterest":'<path d="M12 21s6-6.2 6-11a6 6 0 0 0-12 0c0 4.8 6 11 6 11z"/><circle cx="12" cy="10" r="2.2"/>',
 "Linktree":'<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
}
def icon(name): return f'<svg class="tix__icon" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON.get(name,"")}</svg>'
def tix(L):
    return "".join(f'<a class="tix" href="{u}" target="_blank" rel="noopener"><span class="tix__stub">{icon(p)}<span>{p}</span></span><span class="tix__label">{lab[L]}</span><span class="tix__arrow" aria-hidden="true">↗</span></a>' for p,lab,u in TAROT_LINKS)
def tarot(L):
    z=L=='zh'
    return f'''
<div class="wrap project-hero">
  <p class="code">OKL/EXP-002 · YouTube · <span class="sticker sticker--live" style="margin-left:6px">Live</span></p>
  <h1 style="margin-top:18px">Daily Reset<br>Tarot</h1>
  <p class="lead">{"YouTube 每日塔羅。每天抽一張牌，給你一個提示，讓一天重新開始。逢星期日更有一週生活預測。" if z else "A daily tarot reading on YouTube. One card a day, one prompt, a fresh start. Every Sunday: a life forecast for the week ahead."}</p>
  <div class="ticket" style="margin-top:32px">
    <div class="ticket__stub"><span class="code">{"每日 + 逢星期日" if z else "Daily + Sundays"}</span><b>{"已推出" if z else "Out now"}</b></div>
    <div class="ticket__go"><a class="btn" style="background:#1a1a1a;color:#f3f0e8" href="https://www.youtube.com/@DailyResetTarot" target="_blank" rel="noopener">{"YouTube 今日塔羅" if z else "Today's reading"} ↗</a><a class="btn" href="#watch">{"所有平台" if z else "All platforms"}</a></div>
  </div>
</div>
{div(L)}
<section id="watch"><div class="wrap">
  <div class="head"><h2>{"收看及收聽" if z else "Watch & listen"}</h2><p class="code muted">{"一按即達各平台" if z else "One tap to every platform"}</p></div>
  <div class="tix-grid">{tix(L)}</div>
  <div class="player" style="margin-top:56px"><iframe title="Weekly Stars on Spotify" src="https://open.spotify.com/embed/show/{TAROT_SPOTIFY}?utm_source=generator" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe></div>
</div></section>
<section><div class="wrap">
  <h2>{"如何使用" if z else "How to use it"}</h2>
  <div class="facts">
    <div class="fact"><span class="code muted">01</span><h3>{"停一停" if z else "Pause"}</h3><p>{"每天選一個時間，泡一杯飲品，想想今天最想處理的事。" if z else "Pick a moment each day, make a drink, and think about what you most want to work through today."}</p></div>
    <div class="fact"><span class="code muted">02</span><h3>{"抽一張" if z else "Pull"}</h3><p>{"觀看當日的影片，聽聽今天的牌想告訴你甚麼。" if z else "Watch the day's video and hear what today's card wants to tell you."}</p></div>
    <div class="fact"><span class="code muted">03</span><h3>{"重新開始" if z else "Reset"}</h3><p>{"帶著一個提示展開這一天，明天再來。" if z else "Carry one prompt into your day. Come back tomorrow."}</p></div>
  </div>
  <div class="fact fact--wide"><span class="code muted">{"逢星期日" if z else "Every Sunday"}</span><h3>{"一週生活預測" if z else "The week ahead"}</h3><p>{"星期日的影片為你預測整個星期：工作、感情與日常生活，各有一個提示。" if z else "Sunday's video forecasts the whole week: work, relationships and everyday life, each with one prompt."}</p></div>
</div></section>
'''
C['en']['daily-reset-tarot.html']=("Daily Reset Tarot — Outskirt Kids Lab","A daily tarot reading on YouTube from Outskirt Kids Lab, plus a weekly life forecast every Sunday.","Tarot",tarot)
C['zh']['daily-reset-tarot.html']=("Daily Reset Tarot — Outskirt Kids Lab","Outskirt Kids Lab 的 YouTube 每日塔羅，逢星期日更有一週生活預測。","塔羅",tarot)
# ---------- CONTACT
def contact(L):
    z=L=='zh'
    return f'''
<div class="wrap hero contact-page">
  <p class="code">{"聯絡" if z else "Contact"}</p>
  <h1>{"聯絡我們" if z else "Get in touch"}</h1>
  <p class="lead">{"無論是合作、場地、Podcast 嘉賓，或是下一個實驗的構想，都歡迎來信。" if z else "Whether it's a collaboration, a venue, a podcast guest or an idea for the next experiment, we'd love to hear from you."}</p>
  <div class="hero__cta"><a class="btn btn--yellow btn--big" data-mail href="#">{"聯絡我們" if z else "Get in touch"} ↗</a></div>
  <p class="code muted" style="margin-top:18px" data-email-text></p>
  <div class="listen" id="contact-socials" style="margin-top:28px"></div>
</div>
'''
C['en']['contact.html']=("Contact — Outskirt Kids Lab","Get in touch with Outskirt Kids Lab.","Contact",contact)
C['zh']['contact.html']=("聯絡 — Outskirt Kids Lab","聯絡 Outskirt Kids Lab。","聯絡",contact)

for L in ('en','zh'):
    d=ROOT if L=='en' else os.path.join(ROOT,'zh'); os.makedirs(d,exist_ok=True)
    for p in PAGES:
        title,desc,cur,body=C[L][p]
        open(os.path.join(d,p),'w').write(head(L,p,title,desc,cur)+body(L)+foot(L))
# splash (index.html): yellow, just the star; tap to zoom into home.html
def splash(L):
    r="" if L=="en" else "../"
    lang=S[L]["lang"]
    label="Outskirt Kids Lab — tap the star to enter" if L=="en" else "Outskirt Kids Lab — 點擊星星進入"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Outskirt Kids Lab — Made on the outskirts.</title>
<meta name="description" content="An independent London project hub. Made on the outskirts.">
<meta property="og:title" content="Outskirt Kids Lab — Made on the outskirts.">
<meta property="og:description" content="An independent London project hub. Made on the outskirts.">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{"" if L=="en" else "zh/"}">
<meta property="og:image" content="{SITE}/assets/img/social.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f9e800">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="512x512" href="{r}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="prefetch" href="home.html">
<link rel="stylesheet" href="{r}assets/css/okl.css?v={V}">
</head>
<body class="splash" data-root="{r}" data-next="home.html">
<canvas class="grain" id="grain" aria-hidden="true"></canvas>
<a class="splash__star" id="splash-go" href="home.html" aria-label="{label}">{star_block(label)}</a>
<div class="splash__fade" id="splash-fade" aria-hidden="true"></div>
<script src="{r}assets/js/config.js?v={V}"></script>
<script src="{r}assets/js/site.js?v={V}"></script>
</body>
</html>
'''
for L in ('en','zh'):
    d=ROOT if L=='en' else os.path.join(ROOT,'zh')
    open(os.path.join(d,'index.html'),'w').write(splash(L))
# 404 (root, English, absolute asset paths)
nf=head('en','home.html',"Lost on the outskirts — Outskirt Kids Lab","Page not found.","").replace('href="assets/','href="/assets/').replace('src="assets/','src="/assets/').replace('data-root=""','data-root="/"')
nf=nf.replace('href="home.html','href="/home.html').replace('href="podcast.html','href="/podcast.html').replace('href="daily-reset-tarot.html','href="/daily-reset-tarot.html').replace('href="contact.html','href="/contact.html').replace('href="zh/home.html','href="/zh/home.html')
ff=foot('en').replace('src="assets/','src="/assets/').replace('href="contact.html','href="/contact.html')
open(os.path.join(ROOT,'404.html'),'w').write(nf+'<div class="wrap hero"><p class="code">Error 404</p><h1>Lost on<br>the outskirts.</h1><p class="lead">This page doesn\'t exist (yet).</p><div class="hero__cta"><a class="btn btn--yellow" href="/home.html">Back to the hub</a></div></div>\n'+ff)
print("built")
