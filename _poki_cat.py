import re, os, sys

PAGES = ['action-games.html','arcade-games.html','casual-games.html','puzzle-games.html','board-games.html','astra-games.html']

TILE_CSS = '''<style id="poki-cat-css">
.poki-grid2{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px;padding:8px 20px 80px;max-width:1280px;margin:0 auto}
@media (min-width:768px){.poki-grid2{grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:16px}}
@media (min-width:1100px){.poki-grid2{grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}}
.pk-tile{position:relative;display:block;aspect-ratio:1/1;border-radius:16px;overflow:hidden;text-decoration:none;background:linear-gradient(160deg,#221c3a,#12101a);box-shadow:0 8px 22px rgba(0,0,0,.35);border:1px solid rgba(255,255,255,.09);transition:transform .22s ease,box-shadow .22s ease,border-color .22s ease}
.pk-tile:hover{transform:translateY(-4px);border-color:rgba(255,255,255,.22);box-shadow:0 16px 34px rgba(0,0,0,.5)}
.pk-tile img{width:100%;height:100%;object-fit:cover;display:block}
.pk-tile .pk-emoji{position:absolute;inset:0;display:grid;place-items:center;font-size:2.6rem;opacity:.9}
.pk-tile .pk-shade{position:absolute;inset:auto 0 0 0;height:62%;background:linear-gradient(to bottom,rgba(10,8,12,0) 0%,rgba(10,8,12,.62) 45%,rgba(10,8,12,.94) 100%)}
.pk-tile .pk-name{position:absolute;left:12px;right:12px;bottom:11px;color:#f6f3f0;font-size:13px;line-height:1.25;font-weight:700;text-shadow:0 1px 6px rgba(0,0,0,.6)}
.pk-tile .pk-xcat{position:absolute;left:12px;right:12px;bottom:32px;color:#c9c0ff;font-size:11px;line-height:1.3;font-weight:600}
.pk-tile.is-xcat{border-style:dashed;border-color:rgba(124,108,255,.55);background:linear-gradient(160deg,#2c2350,#14111f)}
.pk-tile.is-xcat .pk-emoji{position:static;display:block;font-size:1.9rem;margin:14px 0 0 14px}
</style>'''

def build_tile(href, slug_cat, name, emoji=None, note=None):
    cat, slug = (slug_cat if slug_cat else (None, None))
    prev = None
    if cat and slug:
        p = f'games/{cat}/{slug}/preview.webp'
        if os.path.exists(p):
            prev = p
    if prev:
        visual = f'<img src="{prev}" alt="{name}" loading="lazy" decoding="async">'
    else:
        visual = f'<span class="pk-emoji">{emoji or "🎮"}</span>'
    note_html = f'<span class="pk-xcat">{note}</span>' if note else ''
    return f'<a class="pk-tile" href="{href}">{visual}<span class="pk-shade"></span>{note_html}<span class="pk-name">{name}</span></a>'

def process(page):
    s = open(page, encoding='utf-8').read()
    m = re.search(r'<section class="games-section"><div class="games-grid">(.*?)</div></section>', s, re.S)
    if not m:
        print(page, 'SKIP: grid not found'); return
    inner = m.group(1)
    anchors = re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', inner, re.S)
    tiles, stats = [], {'img':0, 'emoji':0, 'xcat':0}
    for href, body in anchors:
        name_m = re.search(r'<div class="game-name">(.*?)</div>', body, re.S)
        name = re.sub(r'<[^>]+>', '', name_m.group(1)).strip() if name_m else href
        ico_m = re.search(r'<div class="game-icon"[^>]*>(.*?)</div>', body, re.S)
        ico = ''
        if ico_m:
            raw = re.sub(r'<[^>]+>', '', ico_m.group(1)).strip()
            ico = raw
        note_m = re.search(r'<div style="font-size:\.8rem[^"]*"[^>]*>(.*?)</div>', body, re.S)
        note = re.sub(r'<[^>]+>', '', note_m.group(1)).strip() if note_m else None
        if 'xcat-card' in body or (note and href.endswith('-games') or href.endswith('game-shots')):
            tile = build_tile(href, (None, None), name, emoji=ico or '🚀', note=note)
            tile = tile.replace('class="pk-tile"', 'class="pk-tile is-xcat"')
            stats['xcat'] += 1
        else:
            mm = re.match(r'games/([^/]+)/([^/]+)/', href)
            cat, slug = (mm.group(1), mm.group(2)) if mm else (None, None)
            tile = build_tile(href, (cat, slug), name, emoji=ico)
            stats['img' if 'preview.webp' in tile else 'emoji'] += 1
        tiles.append(tile)
    grid = '<section class="games-section"><div class="poki-grid2">' + ''.join(tiles) + '</div></section>'
    s = s[:m.start()] + grid + s[m.end():]
    if 'poki-cat-css' not in s:
        s = s.replace('</head>', TILE_CSS + '</head>', 1)
    open(page, 'w', encoding='utf-8').write(s)
    print(page, len(tiles), 'tiles', stats)

for p in PAGES:
    if os.path.exists(p):
        process(p)
    else:
        print(p, 'missing')
