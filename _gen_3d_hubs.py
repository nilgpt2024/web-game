# -*- coding: utf-8 -*-
"""生成 3 个 3D 品类落地页（3d-browser-games / 3d-car-games / 3d-shooting-games）

思路：页面只列真实可玩的 Astra3D 页（sitemap 内、非 noindex、非 301），
文案讲清"什么是 3D 浏览器游戏、怎么分辨真假 3D、手机能不能玩"，
带 CollectionPage + ItemList + FAQPage 三份 JSON-LD。
"""
import os, re, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://game.suipce.com"
CSS = open("/tmp/poki_cat.css", encoding="utf-8").read()


def meta(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    ti = re.search(r"<title>(.*?)</title>", t, re.S)
    de = re.search(r'<meta name="description" content="([^"]*)"', t)
    name = re.sub(r"<[^>]+>", "", ti.group(1)) if ti else ""
    name = name.split(" - 3D AI Game")[0].split(" | ")[0].strip()
    name = html.unescape(name)
    d = de.group(1) if de else ""
    if ":" in d:
        d = d.split(":", 1)[1].strip()
    d = d.split(". ")[0].rstrip(".")
    return name, d


def card(slug, name, desc, preview):
    if preview:
        inner = f'<img src="{preview}" alt="{html.escape(name)}" loading="lazy" decoding="async">'
    else:
        inner = '<span class="pk-emoji">🎮</span>'
    return (f'<a class="pk-tile" href="games/Astra3D/{slug}/" title="{html.escape(desc)}">'
            f'{inner}<span class="pk-shade"></span><span class="pk-name">{html.escape(name)}</span></a>')


DRIVE = ["apex-run", "citadel-downhill", "fastlane", "formula-racer", "great-tomorrow",
         "grid-hour", "jeep-pass", "knights-on-bikes", "moto-riot", "ocean-drive-fm",
         "ring-rush", "skyrift", "veloce-dubai"]
SHOOT = ["aftershock", "blastyard", "gatefront-shooter", "last-train-0317",
         "polar-shift", "stellar-rift", "vectorfall", "aegis-ironman"]

allslugs = sorted(os.listdir(os.path.join(ROOT, "games", "Astra3D")))
allslugs = [s for s in allslugs if os.path.isdir(os.path.join(ROOT, "games", "Astra3D", s))]
assert set(DRIVE + SHOOT) <= set(allslugs), set(DRIVE + SHOOT) - set(allslugs)

info = {}
for s in allslugs:
    f = os.path.join("games", "Astra3D", s, "index.html")
    name, d = meta(os.path.join(ROOT, f))
    info[s] = dict(name=name, desc=d,
                   preview=(f"assets/astra3d/{s}.webp" if os.path.exists(os.path.join(ROOT, "assets", "astra3d", s + ".webp"))
                             else None))


PAGES = [
    dict(
        slug="3d-browser-games", h1="3D Browser Games",
        title="3D Browser Games - 30 Free 3D Games, No Download | AIGameHub",
        desc=f"30 free 3D browser games that run in a tab with no download: open-world racers, first-person shooters, flight and horror builds. Every page names the model, the stack and the original build.",
        intro=("30 web builds that render real geometry in the tab: open-world racers, first-person shooters, "
               "a flying Iron Man suit, a fogbound harbour and a zombie subway. No download, no launcher, no account - "
               "the game is already running when the page finishes loading."),
        note="Racing and shooting have their own shelves:",
        links=[("3d-car-games", "13 3D car games"), ("3d-shooting-games", "8 3D shooters")],
        tiles=allslugs,
        body=[
            ("h2", "What counts as a 3D browser game"),
            ("p", "A 3D browser game is a build that keeps a camera inside a three-dimensional scene while you play: "
                  "you can move forward, turn, and look up at something above you. Technically it means WebGL - or, "
                  "increasingly, WebGPU - drawing geometry and textures on the GPU of whatever device opened the page. "
                  "Nothing is installed. The engine, the models and the textures are downloaded as ordinary web assets "
                  "and the first frame is composed in your browser tab."),
            ("p", "That distinction matters, because plenty of listings labelled 3D are flat. A side-scroller with "
                  "pre-rendered 3D artwork is still a 2D game: the camera never rotates, the world has no depth "
                  "and every object lives on one plane. The builds on this page are different in kind - the camera "
                  "itself is part of the game, and the world continues behind you when you turn around."),
            ("h2", "Why the first seconds are black"),
            ("p", "A 3D tab has to fetch more before it can draw anything: the engine bundle, the model files, and "
                  "textures that are often dozens of megabytes for a single scene. Until those land, there is "
                  "nothing to show but a black rectangle or a loading bar, so a few seconds of black is normal rather "
                  "than a fault. On a slow connection, or on a build that streams its world in tiles, that wait gets "
                  "longer. If the screen is still empty after roughly fifteen seconds, reload once - a half-finished "
                  "download is the usual cause, not the game itself."),
            ("h2", "How to tell a real 3D build from a flat one"),
            ("p", "Turn the camera. If the horizon shifts with real parallax, if objects nearer than you grow faster "
                  "than objects further away, and if you can walk behind something and see what was hidden, the "
                  "geometry is real. Three more signs: shadows that move with the light rather than being painted "
                  "on, a depth fog that thickens with distance, and a frame rate that drops when a lot is on screen. "
                  "None of those happen in a 2D build pretending to be 3D."),
            ("h2", "Playing on a phone"),
            ("p", "Most of these run on a phone, but the honest answer is that a 3D tab is the hardest thing a mobile "
                  "browser is asked to do. Expect the device to warm up, expect the frame rate to sit lower than on "
                  "desktop, and expect touch controls to replace the keyboard - where a build has them. "
                  "On older phones, a heavy open-world scene may simply refuse to hold a playable frame rate; "
                  "the arcade and puzzle shelves are the better bet there."),
        ],
        faq=[
            ("Are these 3D games really free?", "Yes. Every build on this page opens and plays without payment, "
             "sign-up or download. There is no demo tier and no unlock."),
            ("Do I need a gaming PC?", "No. Anything with a working WebGL implementation will start these - a laptop "
             "with integrated graphics is enough for most. The open-world racers and shooters are the heaviest, so "
             "they benefit most from a discrete GPU."),
            ("Why does a 3D game show a black screen for a few seconds?", "The engine, models and textures are still "
             "arriving. A 3D scene cannot draw its first frame until those files are downloaded and decoded. "
             "A short black pause is normal; a permanently black tab usually means the download stalled - reload once."),
            ("Can I play these on a phone or tablet?", "Most of them, yes. Touch controls replace the keyboard where "
             "the build supports them, and the frame rate is lower than on desktop. Heavy 3D scenes are the first "
             "to struggle on older hardware."),
            ("Were these games made with AI?", "Yes - each page records which model generated the build, what the "
             "model actually did, the stack it used and the original release link, so the claim can be checked "
             "rather than taken on trust."),
        ],
    ),
    dict(
        slug="3d-car-games", h1="3D Car Games",
        title="3D Car Games - 13 Free Browser Racers, No Download | AIGameHub",
        desc="13 free 3D car games in the browser: open-world street racing, downhill time trials, a snow pass in a Jeep, motorbike road rash and a Formula night race. No download, no account.",
        intro=("Thirteen driving builds that run in a tab: open-world street racing, a Las Vegas night circuit, "
               "a snowbound mountain pass, motorbike road rash and a downhill run through a citadel. "
               "Arrow keys or WASD, no download, no account."),
        note="Want the shooters or the full 3D shelf?",
        links=[("3d-shooting-games", "8 3D shooters"), ("3d-browser-games", "all 30 3D games")],
        tiles=DRIVE,
        body=[
            ("h2", "What a browser racing game actually gives you"),
            ("p", "A racing game is the easiest 3D genre to judge in ten seconds: either the car responds to your "
                  "input the way a car should, or it does not. These builds split into two shapes. Track racers hand "
                  "you a circuit and ask for a clean lap; open-world racers drop you on a map with traffic, shortcuts "
                  "and no obvious finish line, and let you decide what the session is about."),
            ("p", "The second shape is where browser racing has quietly got good. A world you can drive across, "
                  "rather than a corridor you repeat, is the thing that makes a tab feel like a game and not a demo. "
                  "It is also the thing that costs the most to load, which is why open-world builds take longer to "
                  "start than a single circuit."),
            ("h2", "Track, downhill or open world"),
            ("p", "Downhill builds give you gravity as the engine: the course falls away, the brakes matter more than "
                  "the throttle, and a single mistimed corner ends the run. Circuit builds are about repeating the same "
                  "corner better each lap. Open-world builds are about the opposite - they reward wandering, and the "
                  "fun is often in finding a road that was not the intended one. If you only have five minutes, take "
                  "a downhill or a circuit; if you have half an hour, take an open world."),
            ("h2", "Snow, night and neon"),
            ("p", "The best-looking builds here are the ones with a strong single light condition: a night race under "
                  "streetlights, a snowy pass where the road disappears into fog, a neon-lit waterfront. That is not "
                  "a coincidence - a browser can afford one dramatic lighting setup far more easily than a full "
                  "day-night cycle, and a single strong light hides the shortcuts a browser build has to take."),
            ("h2", "Controls and device notes"),
            ("p", "Keyboard first: arrow keys or WASD to steer, and on most builds the handbrake or boost sits on a "
                  "shoulder key. Where a build supports touch, on-screen pedals and a steering strip appear instead. "
                  "A 3D racer needs a steady frame rate more than a shooter does - stutter reads as bad handling when "
                  "it is actually the browser dropping frames, so close other heavy tabs before you judge a build's "
                  "driving model."),
        ],
        faq=[
            ("Are these car games free and playable in the browser?", "Yes. All 13 open in a tab with no download, "
             "no install and no account."),
            ("Which of these is open world?", "The street-racing and city builds - FASTLANE, Grid Hour, Great Tomorrow, "
             "Veloce Dubai and Ocean Drive - put you on a map you can drive across rather than a closed circuit."),
            ("Do the car games work on a phone?", "Several do, with on-screen controls replacing the keyboard. "
             "Open-world builds are the heaviest, so a mid-range phone will run them at a lower frame rate than a desktop."),
            ("What controls do I use?", "Arrow keys or WASD to steer and accelerate; the handbrake or boost is usually "
             "on a shoulder key. Each game page lists the exact keys for that build."),
            ("Why does the game take a while to start?", "A 3D scene has to download its engine, models and textures "
             "before it can draw anything. A short black pause is normal on a first load; a cached second load is much faster."),
        ],
    ),
    dict(
        slug="3d-shooting-games", h1="3D Shooting Games",
        title="3D Shooting Games - 8 Free Browser Shooters, No Download | AIGameHub",
        desc="8 free 3D shooters in the browser: squad firefights, a zombie subway, orbital combat, space story missions and a demolition sandbox. Mouse and keyboard, no download, no account.",
        intro=("Eight first- and third-person builds that run in a tab: a squad firefight on a wall, a zombie subway "
               "at 03:17, orbital combat above a planet, a story-driven space shooter and a demolition sandbox. "
               "Mouse look, WASD, no download."),
        note="Prefer driving, or the whole 3D shelf?",
        links=[("3d-car-games", "13 3D car games"), ("3d-browser-games", "all 30 3D games")],
        tiles=SHOOT,
        body=[
            ("h2", "What a browser shooter has to solve"),
            ("p", "Shooting is the genre where a browser build is most obviously measured against a console: aim has "
                  "to feel immediate, hit detection has to agree with what you see, and the camera has to obey the "
                  "mouse without a fight. The mechanism that makes this possible is pointer lock - the browser hands "
                  "the page your raw mouse movement and hides the cursor - and every build here depends on it. "
                  "If your first click does nothing, the page is waiting for that permission; click once inside the "
                  "frame and the cursor disappears."),
            ("p", "What browsers cannot do well is replicate the weight of a console shooter: the recoil patterns, "
                  "the audio cues, the animation budget. So the builds worth playing here aim at something smaller and "
                  "sharper - a single skirmish, a wave, a mission - rather than a 20-hour campaign."),
            ("h2", "Squad, solo, and something else entirely"),
            ("p", "Some of these are firefights against bots: you move, you take cover, you clear a position. "
                  "Others are about the space around you - orbital combat where the arena is a station and the "
                  "danger comes from three dimensions rather than a corridor. One is a demolition sandbox, where the "
                  "shooting is a tool for taking a building apart rather than a duel. Reading which one you are in "
                  "before you start saves the usual five minutes of confusion."),
            ("h2", "Keyboard and mouse, and the mobile caveat"),
            ("p", "These are built for a mouse. Aiming with a thumbstick on a phone is possible where the build offers "
                  "touch controls, but the pace of a shooter punishes it - expect to be slower than you would be with "
                  "a mouse, and expect the smaller screen to hide threats at the edges. On a laptop, close other tabs: "
                  "a shooter is the genre where a dropped frame costs you the fight rather than just looking bad."),
        ],
        faq=[
            ("Are these 3D shooters free?", "Yes - all eight open and play in the browser with no download, "
             "no account and no payment."),
            ("Why does my mouse not aim the camera?", "The build needs pointer lock. Click once inside the game frame; "
             "the cursor should disappear and the mouse will drive the camera. Press Escape to release it."),
            ("Can I play these on a phone?", "Some support touch controls, but a shooter on a touchscreen is limited "
             "by aiming speed. A mouse is the better way to play these."),
            ("Are any of them multiplayer?", "These are single-player builds against bots. Where a build has online "
             "rooms, the game page says so."),
            ("Which one should I start with?", "GATEFRONT for a squad firefight, LAST TRAIN for atmosphere, "
             "VECTORFALL if you want the arena to work in three dimensions rather than on a floor."),
        ],
    ),
]


def build(p):
    tiles = "".join(card(s, info[s]["name"], info[s]["desc"], info[s]["preview"]) for s in p["tiles"])
    cross = " ".join(f'<a href="{u}" style="color:var(--accent);font-weight:600">{t} &rarr;</a>' for u, t in p["links"])
    body_html = []
    for kind, txt in p["body"]:
        if kind == "h2":
            body_html.append(f"<h2>{txt}</h2>")
        else:
            body_html.append(f"<p>{txt}</p>")
    faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in p["faq"])
    url = f"{BASE}/{p['slug']}"
    ld = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": p["h1"],
         "url": url, "description": p["desc"], "isPartOf": {"@type": "WebSite", "name": "AIGameHub", "url": BASE}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": p["h1"],
         "numberOfItems": len(p["tiles"]),
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": info[s]["name"],
                              "url": f"{BASE}/games/Astra3D/{s}/"} for i, s in enumerate(p["tiles"])]},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]
    lds = "".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<meta name="robots" content="index,follow"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:title" content="{p['title']}"><meta property="og:description" content="{p['desc']}">
<meta property="og:site_name" content="AIGameHub"><meta property="og:image" content="{BASE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<link rel="stylesheet" href="style.css">
<style id="poki-cat-css">{CSS}</style>
{lds}
</head><body><main>
<section class="category-hero"><div class="container">
<a href="./" class="back-link"><i class="fas fa-arrow-left"></i> Back to Home</a>
<h1 class="category-title">{p['h1']}</h1>
<p class="category-description">{p['intro']}</p>
<p style="margin:1.1rem 0 0;font-size:.95rem;opacity:.8">{len(p['tiles'])} games &middot; browser play &middot; no download &middot; no account</p>
<p style="margin:.9rem 0 0">{p['note']} {cross}</p>
</div></section>
<div class="content-wrap">
<section class="games-section"><div class="poki-grid2">{tiles}</div></section>
{''.join(body_html)}
<h2>Questions people ask</h2>
{faq_html}
<p style="margin-top:2rem"><a href="astra-3d-games">See the full AI 3D shelf &rarr;</a> &nbsp;|&nbsp; <a href="game-shots">Swipe through Game Shots &rarr;</a></p>
</div>
</main><script src="analytics.js" defer></script></body></html>"""


for p in PAGES:
    out = build(p)
    open(os.path.join(ROOT, p["slug"] + ".html"), "w", encoding="utf-8").write(out)
    print(f"{p['slug']:24s} tiles={len(p['tiles']):3d} 字数≈{len(re.sub('<[^>]+>','',out))} 字节={len(out)}")
