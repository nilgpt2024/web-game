# -*- coding: utf-8 -*-
"""生成 Astra3D（AI 3D 大作）分类：封面图 + script.js 数据块 + 独立分类落地页。

数据源：/home/user/Doubao/chats/38442499804403458/astra_games.json（rpcx.io 合集结构化数据）
所有条目均为「第三方托管 + 外链直达」，不复制游戏文件；封面为作者公开缩略图，标注作者与原帖。
"""
import json, os, re, subprocess, html, datetime
from _astra3d_hubcopy import CLUSTERS, FAQ, XCAT

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = "/home/user/Doubao/chats/38442499804403458/astra_games.json"
COVER_DIR = os.path.join(ROOT, "assets", "astra3d")

# 精选：全部为可被 iframe / 外链正常访问的 3D 大作（2026-12-23 实测 200）
PICKS = [
    "vectorfall", "konoha-arena", "shieldr-16bit", "vibecreai-mecha-city", "knights-on-bikes",
    "aftershock", "formula-racer", "hit-and-run", "skyrift", "great-tomorrow",
    "ring-rush", "fastlane", "grid-hour", "veloce-dubai", "apex-run",
    "jeep-pass", "citadel-downhill", "blastyard", "duskward", "polar-shift",
    "moto-riot", "gatefront-shooter", "stellar-rift", "last-train-0317", "exposure",
    "slop-hill", "aegis-ironman", "ocean-drive-fm", "rings-of-cronus", "keyboard-skies",
]

# 手工核对的中文名（缺失时回退到合集 zh 名）
ZH = {}

NAME_OVERRIDE = {
    "vectorfall": "VECTORFALL — Orbital Combat",
    "konoha-arena": "Konoha Battle Arena",
    "shieldr-16bit": "SHIELDR 3D",
    "vibecreai-mecha-city": "VibeCreAI: Mecha City Destruction",
    "skyrift": "SKYRIFT: Sky City Racing",
    "great-tomorrow": "Great Tomorrow",
    "rings-of-cronus": "Rings of Cronus",
    "slop-hill": "Slop Hill: Morrow Quay",
}

DESC_OVERRIDE = {
    "shieldr-16bit": "The author rebuilt his own 16-bit shooter in 3D: Astra 6.3 wrote the Three.js scene and a Blender pipeline produced the models, and the original 16-bit version stays playable on the same site.",
}

ICONS = {
    "vectorfall": "🤖", "konoha-arena": "🥋", "shieldr-16bit": "🛡️", "vibecreai-mecha-city": "🏙️",
    "knights-on-bikes": "🏍️", "aftershock": "💥", "formula-racer": "🏎️", "hit-and-run": "🚗",
    "skyrift": "🌆", "great-tomorrow": "🌇", "ring-rush": "🏁", "fastlane": "🛣️",
    "grid-hour": "⏱️", "veloce-dubai": "🏙️", "apex-run": "🌑", "jeep-pass": "🏔️",
    "citadel-downhill": "🚵", "blastyard": "🧨", "duskward": "🔥", "polar-shift": "❄️",
    "moto-riot": "🏍️", "gatefront-shooter": "🎯", "stellar-rift": "🚀", "last-train-0317": "🧟",
    "exposure": "🕯️", "slop-hill": "🌫️", "aegis-ironman": "🦾", "ocean-drive-fm": "🌴",
    "rings-of-cronus": "🛹", "keyboard-skies": "⌨️",
}


def load_games():
    data = json.load(open(SRC, encoding="utf-8"))
    return {d["slug"]: d for d in data}


def esc(s):
    return html.escape(s or "", quote=True)


def jsq(s):
    return "'" + (s or "").replace("\\", "\\\\").replace("'", "\\'") + "'"


def fetch_covers(games):
    os.makedirs(COVER_DIR, exist_ok=True)
    made = 0
    for slug in PICKS:
        g = games[slug]
        out = os.path.join(COVER_DIR, slug + ".webp")
        if os.path.exists(out):
            continue
        thumb = g.get("img") or ""
        if not thumb:
            continue
        tmp = "/tmp/astra3d_%s.jpg" % slug
        url = "https://game.rpcx.io/" + thumb
        r = subprocess.run(["curl", "-sL", "--max-time", "25", url, "-o", tmp])
        if r.returncode != 0 or not os.path.exists(tmp) or os.path.getsize(tmp) < 2000:
            print("  ! 封面下载失败", slug)
            continue
        subprocess.run(["convert", tmp, "-resize", "640x", "-quality", "80", out], check=False)
        if os.path.exists(out):
            made += 1
        os.remove(tmp)
    print("封面生成:", made, "->", COVER_DIR)


def build_js_block(games):
    lines = ["const gamesData ={", "    // AI 3D 大作：第三方作者托管的 3D 网页游戏，外链直达、不复制文件（2026-12-23 实测可访问）", "    Astra3D: ["]
    for slug in PICKS:
        g = games[slug]
        name = NAME_OVERRIDE.get(slug) or g.get("name_en") or g.get("name")
        desc = DESC_OVERRIDE.get(slug) or (g.get("desc_en") or g.get("desc") or "").strip()
        zh_name = ZH.get(slug) or g.get("name") or name
        zh_desc = (g.get("desc") or "").strip()
        cover = "assets/astra3d/%s.webp" % slug
        if not os.path.exists(os.path.join(ROOT, cover)):
            cover = ""
        tags = "/".join(g.get("tags", []))
        source = "GPT Astra 3D · rpcx.io 合集"
        fields = [
            "name: " + jsq(name), "lang: 'no_need'", "added: '2026-12-23'",
            "path: " + jsq("games/Astra3D/%s/index.html" % slug), "preview: " + jsq(cover),
            "icon: " + jsq(ICONS.get(slug, "🎮")), "desc: " + jsq(desc),
            "nameZh: " + jsq(zh_name), "descZh: " + jsq(zh_desc),
            "author: " + jsq(g.get("creator", "")), "source: " + jsq(source),
            "model: 'GPT-6.3 Astra'", "post: " + jsq(g.get("tweet", "")),
            "tags: " + jsq(tags), "externalUrl: " + jsq(g["url"]), "external: true", "isNew: true",
        ]
        lines.append("        { " + ", ".join(fields) + " },")
    lines[-1] = lines[-1].rstrip(",")
    lines += ["    ],"]
    return "\n".join(lines)


def patch_script(block):
    p = os.path.join(ROOT, "script.js")
    src = open(p, encoding="utf-8").read()
    if "Astra3D:" in src:
        # 已有旧块：整块替换
        start = src.index("const gamesData ={")
        end = src.index("    ],", start) + len("    ],")
        src = src[:start] + block + src[end:]
    else:
        start = src.index("const gamesData ={")
        src = src[:start] + block + "\n" + src[start + len("const gamesData ={"):]
    open(p, "w", encoding="utf-8").write(src)
    print("script.js 已更新 Astra3D 条目")


def patch_category_name():
    p = os.path.join(ROOT, "script.js")
    src = open(p, encoding="utf-8").read()
    if "'Astra3D': 'AI 3D'" in src or "\"Astra3D\": 'AI 3D'" in src:
        return
    src = src.replace("        'Casual': 'games.filter.casual',",
                      "        'Casual': 'games.filter.casual',\n        'Astra3D': 'AI 3D',", 1)
    open(p, "w", encoding="utf-8").write(src)
    print("分类名映射已加 Astra3D -> AI 3D")


FOOTER = open(os.path.join(ROOT, "astra-games.html"), encoding="utf-8").read()
FOOT = FOOTER[FOOTER.index('<footer class="footer">'):]


def render_clusters():
    out = []
    for item in CLUSTERS:
        slug, title, lead, *paras = item
        body = "\n".join("<p>%s</p>" % p for p in paras)
        out.append('<h2 id="%s">%s</h2>\n<p>%s</p>\n%s' % (slug, title, lead, body))
    return "\n".join(out)


def render_faq():
    out = []
    for anchor, q, a in FAQ:
        out.append(
            '<h3 id="%s" style="font-size:1.1rem;margin:1.6rem 0 .5rem">%s</h3>\n<p>%s</p>' % (anchor, q, a)
        )
    return '<div class="faq">\n' + "\n".join(out) + "\n</div>"


def render_xcat():
    out = []
    for href, ico, name, note in XCAT:
        out.append(
            '<a class="hub-card xcat" href="%s"><span class="xcat-ico">%s</span>'
            '<h3>%s</h3><p>%s</p></a>' % (href, ico, html.escape(name), html.escape(note))
        )
    return "\n".join(out)


def build_hub(games):
    cards = []
    for i, slug in enumerate(PICKS):
        g = games[slug]
        name = g.get("name_en") or g.get("name")
        desc = DESC_OVERRIDE.get(slug) or (g.get("desc_en") or g.get("desc") or "").strip()
        cover = "assets/astra3d/%s.webp" % slug
        img = ('<img src="%s" alt="%s screenshot" loading="lazy" class="hub-cover">' % (cover, esc(name))) if os.path.exists(os.path.join(ROOT, cover)) else ""
        tagname = " / ".join(g.get("tags", []))
        author = g.get("creator", "")
        block = (
            '<a class="hub-card" href="games/Astra3D/' + slug + '/">\n'
            '  <div class="hub-media">' + img + '<span class="hub-badge">' + esc(ICONS.get(slug, "🎮")) + '</span></div>\n'
            '  <div class="hub-body"><h3>' + esc(name) + '</h3><p>' + esc(desc) + '</p>'
            '<span class="hub-credit">by ' + esc(author) + ' · ' + esc(tagname) + '</span></div>\n</a>'
        )
        cards.append(block)

    total = len(PICKS)
    ld_items = ",".join(
        '{"@type":"ListItem","position":%d,"url":"https://game.suipce.com/astra-3d-games","name":%s}'
        % (i + 1, json.dumps(games[s].get("name_en") or games[s].get("name"))) for i, s in enumerate(PICKS)
    )

    tpl = open(os.path.join(ROOT, "_astra3d_hub.tpl"), encoding="utf-8").read()
    page = (tpl.replace("@@N@@", str(total))
               .replace("@@ITEMS@@", ld_items)
               .replace("@@CARDS@@", "\n".join(cards))
               .replace("@@CLUSTERS@@", render_clusters())
               .replace("@@FAQ@@", render_faq())
               .replace("@@XCAT@@", render_xcat())
               .replace("@@FOOT@@", FOOT))
    open(os.path.join(ROOT, "astra-3d-games.html"), "w", encoding="utf-8").write(page)
    print("astra-3d-games.html 已生成，卡片数:", total)


def patch_index():
    p = os.path.join(ROOT, "index.html")
    src = open(p, encoding="utf-8").read()
    # 目录分类筛选按钮
    if 'data-category="Astra3D"' not in src:
        anchor = '<button class="filter-btn" data-category="Puzzle"'
        chip = ('<button class="filter-btn" data-category="Astra3D" role="tab" aria-selected="false"> '
                '<span data-i18n="games.filter.astra3d">AI 3D</span> '
                '<span class="count" data-count="cat:Astra3D">30</span> </button> ')
        src = src.replace(anchor, chip + anchor, 1)
    # 页脚 AI 合集
    if 'astra-3d-games' not in src:
        src = src.replace('<li><a href="astra-games">GPT-6 Astra Games</a></li>',
                          '<li><a href="astra-3d-games">AI 3D Blockbusters</a></li><li><a href="astra-games">GPT-6 Astra Games</a></li>', 1)
    open(p, "w", encoding="utf-8").write(src)
    print("index.html 已更新筛选项与页脚入口")


def patch_astra_catalog():
    p = os.path.join(ROOT, "astra-games.html")
    src = open(p, encoding="utf-8").read()
    if "astra-3d-games" in src:
        return
    src = src.replace('<a href="./" class="back-link">',
        '<p style="margin:0 auto 1.4rem;max-width:760px;background:rgba(124,108,255,.08);border:1px solid rgba(124,108,255,.25);border-radius:12px;padding:14px 18px;color:var(--text-secondary)">Looking for the 3D builds instead? <a href="astra-3d-games" style="color:var(--accent);font-weight:600">AI 3D Blockbusters &rarr;</a></p><a href="./" class="back-link">', 1)
    open(p, "w", encoding="utf-8").write(src)
    print("astra-games.html 已加 3D 分类入口")


def patch_sitemap_gen():
    p = os.path.join(ROOT, "_gen_sitemap.py")
    src = open(p, encoding="utf-8").read()
    if '"astra-3d-games"' in src:
        return
    src = src.replace('    ("astra-games", "astra-games.html", 0.9, "daily"),',
                      '    ("astra-games", "astra-games.html", 0.9, "daily"),\n    ("astra-3d-games", "astra-3d-games.html", 0.9, "daily"),', 1)
    open(p, "w", encoding="utf-8").write(src)
    print("_gen_sitemap.py 已登记 astra-3d-games")


if __name__ == "__main__":
    games = load_games()
    missing = [s for s in PICKS if s not in games]
    assert not missing, missing
    fetch_covers(games)
    block = build_js_block(games)
    patch_script(block)
    patch_category_name()
    build_hub(games)
    patch_index()
    patch_astra_catalog()
    patch_sitemap_gen()
    print("完成")
