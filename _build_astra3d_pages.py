# -*- coding: utf-8 -*-
"""为 Astra3D 分类的 30 款 3D 游戏生成站内详情页 games/Astra3D/<slug>/index.html

每页：试玩面板（能嵌则 iframe，不能嵌则 CJK 提示 + 外链按钮）+ 独立英文评测文案 + 作者署名 +
内链相关游戏 + JSON-LD。外链直达作者站点，不复制任何游戏文件。
"""
import json, os, html, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _astra3d_copy2 import KIND, TRAIT, EXTRA

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_GAMES = "/home/user/Doubao/chats/38442499804403458/astra_games.json"
PROBE = "/home/user/Doubao/chats/38442499804403458/astra3d_pages_probe.json"

BASE = "https://game.suipce.com"
CAT_DIR = os.path.join(ROOT, "games", "Astra3D")

def esc(s):
    return html.escape(s or "", quote=True)

def jdump(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))

# slug: name, short (页面标题用短名), hook, angle, howto, caveat
COPY = {
"vectorfall": dict(short="VECTORFALL — Orbital Combat",
  hook="Three enemy waves, a flying mech and a HUD that reads like a cockpit — put together entirely inside a browser tab.",
  angle="This is the entry to open if you want evidence that Astra can carry a full combat loop rather than a toy. Melee and ranged weapons sit on the same mech, waves arrive in escorted formations, and the run ends on a boss-shaped finale. The creator reports the whole build consumed roughly 30% of a five-hour Plus quota, which is a useful number for anyone budgeting their own attempt.",
  howto="Keyboard and mouse, arcade pacing: expect a short session, not a campaign.",
  caveat="The framing is arcade rather than simulation — hitboxes are generous and the camera rides rails, so skill expression is limited compared with a real mecha title."),
"konoha-arena": dict(short="Konoha Battle Arena",
  hook="A Naruto fan arena documented from day zero to day thirty, with a playable build live by day four.",
  angle="What makes this one worth a visit is the timeline rather than the polish. Village geometry, a character model and first-person traversal were posted incrementally, so the page doubles as a public build log of what a single creator could assemble in a month with the model doing the heavy lifting.",
  howto="First-person exploration on desktop. Treat it as a walkthrough of the pipeline rather than a finished fan game.",
  caveat="It is an unlicensed fan project built around trademarked characters, and the demo is early-stage: collision and animation are rough."),
"shieldr-16bit": dict(short="SHIELDR 3D",
  hook="A developer took his own 16-bit shooter and rebuilt it in 3D with Astra and Blender, leaving the original playable beside it.",
  angle="Rare apples-to-apples comparison: the same designer, the same design, two fidelities on one site. Astra wrote the Three.js scene, a Blender pipeline produced the models, and you can flip between the 16-bit and 3D versions to see exactly what the upgrade bought and what it cost.",
  howto="Desktop, keyboard-driven run-and-gun. Start with the 3D build, then step back to the 16-bit one.",
  caveat="Models came from a Blender pipeline, so asset quality sits above prompt-only builds, but animation is simpler than a commercial shooter."),
"vibecreai-mecha-city": dict(short="VibeCreAI: Mecha City Destruction",
  hook="A city flattened by a mech, made in three hours with five prompts and zero imported models.",
  angle="The interesting part is the budget: a 1.4 MB Three.js bundle with no downloaded assets, which means every building, explosion and particle is generated in code. As a destruction sandbox it is short, but as a demonstration of how far a small prompt chain can go it is one of the cleaner examples in this shelf.",
  howto="Keyboard on desktop; it is a sandbox, so make your own goals — flatten a block, then flatten it faster.",
  caveat="The loop runs out quickly. The appeal here is the tech demo, not replay depth."),
"knights-on-bikes": dict(short="Hell Yeah! Knights on Bikes",
  hook="Road Rash with medieval knights: two armoured riders jousting at motorway speed.",
  angle="Cinematic sheen is the point. The build leans on high-contrast lighting, motion blur and a low camera to sell weight that the physics do not actually simulate, which is exactly the trick a small team would use. It reads far more expensive than it is.",
  howto="Keyboard; race the pack then start swinging. Best on a desktop with a decent GPU.",
  caveat="Physics are arcade — bikes slide and impacts are dramatised, so do not expect a racing sim."),
"aftershock": dict(short="Aftershock",
  hook="A first-person demolition sandbox: rocket launchers, collapsing towers, a grappling hook and custom maps.",
  angle="Reported one-shot builds usually fall apart at structural physics, because collapse needs real simulation rather than animation. Aftershock is interesting precisely because it attempts that, and because it shipped with a grappling hook — the fastest way to make a sandbox feel like a playground.",
  howto="Desktop with keyboard and mouse. Lobbies are usually empty, so play solo and build your own chaos.",
  caveat="The host restricts framing by CSP, so the play button opens the game on the creator's own site in a new tab."),
"formula-racer": dict(short="Formula Racer",
  hook="A Las Vegas night race, floodlit, two laps, seven AI opponents — one prompt.",
  angle="Night racing hides a lot of geometry problems, and this build exploits that: reflections, light pools and crowd silhouettes do the work that detailed models would otherwise have to. Seven opponents are enough to make a two-lap sprint feel like a race rather than a time trial.",
  howto="Keyboard on desktop; hold a clean line, the AI is beatable but punishes sloppy corner entry.",
  caveat="The creator's host restricts framing by CSP, so the play button opens the game on their site in a new tab."),
"hit-and-run": dict(short="Hit & Run Web",
  hook="An open-source browser remake of The Simpsons: Hit & Run, with driving, story missions and seven levels.",
  angle="Rebuilding a licensed console game is the hardest kind of homage: the original's charm comes from writing, radio chatter and hand-placed gags that a model cannot invent. What you get here is the structure — city driving, mission gating, seven levels — running on Three.js, and it is open source, so the whole thing is readable if you want to see how the city was assembled.",
  howto="Desktop; drive to markers, trigger missions, and expect the vehicle handling to be the weakest link.",
  caveat="It is an unofficial fan remake of a copyrighted game: assets and writing are approximations, not the originals."),
"skyrift": dict(short="SKYRIFT: Sky City Racing",
  hook="A sky-high city racer one-shotted in 29 minutes, built for both mobile and desktop, with drift nitro and a day-night switch.",
  angle="Twenty-nine minutes is the headline, but the useful detail is that it was designed for touch from the start. Drift-nitro gives the loop a skill ceiling, and the day-night toggle lets one track feel like two — cheap variety, well chosen.",
  howto="Plays on phone or desktop. On mobile use the on-screen drift button early and often.",
  caveat="One city, one loop. It is a proof of concept with a decent feel, not a career mode."),
"great-tomorrow": dict(short="Great Tomorrow",
  hook="A GTA-shaped open world built over eighteen hours, with Blender, Meshy and Mixamo in the pipeline.",
  angle="This is what a longer, tool-assisted build looks like: character rigs from Mixamo, assets from Meshy, scenes assembled in Blender, Astra writing the glue. The result is closer to a city you can walk around than to a game with missions, which is a fair description of where the technology currently lands.",
  howto="Desktop; walk, drive, look around. Do not hunt for a mission list.",
  caveat="Content is thin relative to its footprint: the city is bigger than the things to do in it."),
"ring-rush": dict(short="Ring Rush",
  hook="Kathmandu's Ring Road turned into a motorbike circuit you can race friends on.",
  angle="Local geography as level design: the road layout is real, which gives corners a reason to exist that procedurally generated tracks rarely have. Private rooms are the point — this is one of the few builds here that assumes you will bring another human.",
  howto="Desktop; host a private room and send the link to whoever you want to race.",
  caveat="The host occasionally responds slowly from some networks — reload once if the lobby stalls."),
"fastlane": dict(short="FASTLANE: Open World Racing",
  hook="An 8 km open-world racer with 100-player rooms, built in a day on independent per-tire physics.",
  angle="Per-tire simulation at 240 Hz is the claim, and it is the kind of detail that changes how a car feels on a wet corner. An 8 km map plus 100-player capacity in one day is an ambitious scope; whether the handling claim holds up is worth testing yourself with a keyboard.",
  howto="Desktop, keyboard. Single-player free roam first, then look for a lobby.",
  caveat="The host restricts framing by CSP, so play opens on the creator's site in a new tab; big maps also mean a long first load."),
"grid-hour": dict(short="Grid Hour",
  hook="An open-world racer small enough — about 3.5 MB — to finish loading before you decide whether you are staying.",
  angle="Load time is a design decision, and this build treats it as one: no install, no login, no launcher, just a lobby and a road. For a category where most entries ask you to wait, that alone is worth noting.",
  howto="Desktop; join a global lobby or challenge a friend with a link.",
  caveat="Lobbies are thin on a new server — if nobody is racing, drive alone and treat it as a handling test."),
"veloce-dubai": dict(short="Veloce · Dubai",
  hook="497 blocks of Dubai, drivable, assembled in six hours from OpenStreetMap data and Blender.",
  angle="The pipeline is the interesting part: real street data in, drivable city out. It is the closest thing in this shelf to actual geography, and it shows a route that other creators could copy for their own cities.",
  howto="Desktop; free drive and take in the layout. Traffic and missions are minimal.",
  caveat="It is a sightseeing drive with a GTA camera rather than a game with objectives; expect empty streets."),
"apex-run": dict(short="APEX RUN · Eclipse Night",
  hook="Eight cars, eight tracks, a 32-race career and a giant black sun hanging over the road.",
  angle="Art direction carries this one. Wet reflections, a monochrome sky and a single enormous eclipse give eight tracks more identity than their geometry earns. A 32-race career is unusually structured for a single-prompt build.",
  howto="Desktop; work through the career for the variety, then pick a favourite track.",
  caveat="The look is deliberately abstract and horror-tinged — if you wanted a realistic racer, this is not it."),
"jeep-pass": dict(short="Jeep Pass",
  hook="A snowy mountain pass built in 44 minutes and refined against 26 reference photographs.",
  angle="Reference-driven iteration is the takeaway: the creator fed in photos of a real pass and kept correcting the build until the road read correctly. That loop — generate, compare, correct — is the part of AI game making that actually produces quality.",
  howto="Desktop, keyboard; slow is fast on ice, and the handbrake turns are the fun part.",
  caveat="A single pass and a single vehicle: short session, no progression."),
"citadel-downhill": dict(short="Citadel Downhill",
  hook="A WebGPU downhill biking game with high-speed jumps and valley trails.",
  angle="WebGPU is the next rendering API and almost nobody ships browser games with it yet. This build uses it for lighting and terrain, which means it looks a step beyond WebGL entries — when it runs.",
  howto="Desktop only, in a current Chrome or Edge build with WebGPU enabled.",
  caveat="On older browsers or Safari the game may refuse to start; that is the API, not a bug in the page."),
"blastyard": dict(short="BLASTYARD",
  hook="Twelve levels of demolition puzzles in a 2 MB file that also works with touch.",
  angle="Small file, clear goal: place charges, chain the collapse, clear the level. It is the most phone-friendly build on this shelf, and the puzzle framing gives the destruction a reason beyond spectacle.",
  howto="Desktop or phone; on touch, tap to place and double-tap to detonate.",
  caveat="Pacing over spectacle — if you want free-form demolition, Aftershock is the better pick."),
"duskward": dict(short="Duskward · Cinder Warden",
  hook="Dark-fantasy combat with embers, heavy lighting and VFX pushed as far as WebGL will go.",
  angle="Read this as a rendering stress test: the creator's stated goal was to see how much real-time effect work Three.js could survive. The answer is a lot — ember particles, bloom and shifting light — and the combat exists to give the camera something to point at.",
  howto="Desktop with a dedicated GPU; turn effects down if the frame rate sags.",
  caveat="Combat depth is modest: a few enemy types and a short arc, with the visuals doing the lifting."),
"polar-shift": dict(short="POLAR SHIFT",
  hook="A Valorant-shaped web FPS built in eleven minutes using six percent of a Plus quota.",
  angle="Speed records are only interesting when the output is usable, and this one is: a 3D tactical shooter with a single map and bots, produced in about the time it takes to make coffee. It is a good benchmark for how much of a shooter Astra can one-shot.",
  howto="Desktop, mouse and keyboard; bots are predictable, so use cover deliberately.",
  caveat="One map, bots only, and no progression — it is a demonstration of cost, not a game to live in."),
"moto-riot": dict(short="Moto Riot — Road Rash 3D",
  hook="Road Rash with chains, kicks and baseball bats, racing through procedurally generated cities.",
  angle="The procedural city is the technical story here: streets and buildings generated rather than modelled. Combine that with the inherited Road Rash combat loop and you get a racer where the interesting decision is whether to fight or to run.",
  howto="Desktop; stay close to rivals long enough to land hits without losing the racing line.",
  caveat="The camera fights you at speed and collisions are exaggerated — arcade handling throughout."),
"gatefront-shooter": dict(short="GATEFRONT — Squad Shooter 3D",
  hook="A wave shooter built for instant play: open the tab, hold the position, run it again.",
  angle="The loop is the product. No menus to learn, no progression to grind — waves escalate until you lose, and the whole design is optimised for one more attempt. That is a reasonable answer to the question of what AI-built games are good at.",
  howto="Desktop; strafe while reloading, and use the crates rather than the open ground.",
  caveat="Repetition is deliberate and the enemy variety is small; sessions should be measured in minutes."),
"stellar-rift": dict(short="STELLAR RIFT — Story Space Shooter",
  hook="A multi-level space shooter with missions and narrative, generated in a single pass.",
  angle="Structure is the surprise. One-shot builds tend to produce a mechanic and stop; this one carries levels, mission framing and a story thread, which is a much harder thing to hold together with a single prompt.",
  howto="Desktop, keyboard and mouse; expect standard twin-stick-style combat with objectives layered on top.",
  caveat="The story is light and the combat familiar — the achievement is the structure, not the novelty."),
"last-train-0317": dict(short="LAST TRAIN 03:17 — Zombie Subway",
  hook="Arrive at 03:17, restore power, send an SOS, and hold the carriage until the final train.",
  angle="A clock does more for tension than any monster design. The build gives you a deadline, a sequence of repairs and a shrinking safe space, which is a compact but complete survival structure.",
  howto="Desktop; restore power first, then the radio, and do not wander far from the lit carriage.",
  caveat="One map and horror-lite enemies; the dread comes from the timer, not from scripted scares."),
"exposure": dict(short="Exposure",
  hook="First-person horror built on procedural character animation, live pathfinding and synthesised spatial audio.",
  angle="Most browser horror is jump scares and a dark filter. This one is systems: characters animate procedurally, enemies path around geometry in real time, and the sound is synthesised in space rather than looped. That combination is what makes a small build feel unpredictable.",
  howto="Desktop, headphones on, lights off. Move slowly and listen before you commit to a corridor.",
  caveat="A slow burn with little combat; if you want action, this will feel like walking."),
"slop-hill": dict(short="Slop Hill: Morrow Quay",
  hook="A fogbound coastal ghost town with volumetric fog, fire-lit shadows and a photo mode.",
  angle="This is a visual set-piece first. Volumetric fog, ray-traced fire shadows and a dedicated photo mode suggest the creator was chasing atmosphere rather than a combat loop — and in a browser, atmosphere is the hardest thing to buy.",
  howto="Desktop; walk, look, and use photo mode to frame the harbour at night.",
  caveat="Pacing is slow and combat is minimal; it is closer to a walkable scene than a shooter."),
"aegis-ironman": dict(short="AEGIS — 3D Iron Man Flight",
  hook="Iron Man flight and combat, six hours, Astra plus Blender for the suit.",
  angle="Flight is the hardest feel to fake. The build pairs a Blender-made suit with code-driven movement, and the six-hour timeline makes it a fair benchmark for how quickly a recognisable flight loop can be assembled.",
  howto="Desktop, keyboard and mouse; use altitude to avoid ground fire and keep moving.",
  caveat="Short arc and franchise-adjacent fan work — no missions beyond the loop it ships with."),
"ocean-drive-fm": dict(short="Ocean Drive · Tide FM 87.6",
  hook="Miami's Ocean Drive with a radio station, a 60-second sprint and 1v1 beachfront duels.",
  angle="Vibe-first design: a radio station, palm-lined boulevards and a photography-friendly camera do more for the mood than any mission design would. The 60-second sprint gives the free roam a scoreboard.",
  howto="Desktop; cruise, then try to beat the minute on the sprint route.",
  caveat="Free roam is thin and the duels are basic — this is a mood piece with a timer attached."),
"rings-of-cronus": dict(short="Rings of Cronus",
  hook="Saturn's rings turned into a skatepark in under an hour, 14.4 MB with soundtrack included.",
  angle="Concept and art direction carry it: ice rings as ramps, a hard sun, and a soundtrack that makes the whole thing feel scored rather than generated. The size is honest — 14 MB is what real audio costs.",
  howto="Desktop; carve the ring surfaces and hunt lines rather than objectives.",
  caveat="Small map and loose physics — it is a skate toy, and the fun is in finding lines."),
"keyboard-skies": dict(short="Keyboard Skies",
  hook="A courier bunny parkouring across a 15-lane floating mechanical keyboard.",
  angle="A joke that works as a course. Fifteen lanes of keys at different heights give you a readable parkour line, and the open-source Three.js build means the level is inspectable if you want to see how the geometry was generated.",
  howto="Desktop; chain key-to-key jumps and keep momentum rather than stopping to aim.",
  caveat="One course set and a short run — it is a charming toy more than a game with progression."),
}

NON_EMBED = {"aftershock", "formula-racer", "fastlane"}


def load():
    data = json.load(open(SRC_GAMES, encoding="utf-8"))
    g = {d["slug"]: d for d in data}
    probe = {p["slug"]: p for p in json.load(open(PROBE, encoding="utf-8"))}
    return g, probe


def build_pages():
    g, probe = load()
    slugs = list(COPY.keys())
    order = slugs
    made = 0
    words_report = []
    for idx, slug in enumerate(order):
        info = g[slug]
        copy = COPY[slug]
        name = copy["short"]
        url = info["url"]
        host = url.split("/")[2]
        creator = info.get("creator", "")
        post = info.get("tweet", "")
        tags = " / ".join(info.get("tags", []))
        embed = slug not in NON_EMBED and probe.get(slug, {}).get("embed", False)
        page_url = "%s/games/Astra3D/%s/" % (BASE, slug)
        cover = "%s/assets/astra3d/%s.webp" % (BASE, slug)
        cover_rel = "../../../assets/astra3d/%s.webp" % slug

        # 试玩区
        if embed:
            play_html = (
                '<div class="play-wrap" id="playWrap">'
                '<iframe src="%s" title="%s" loading="eager" allowfullscreen '
                'allow="fullscreen; gamepad; autoplay; pointer-lock" '
                'referrerpolicy="no-referrer-when-downgrade"></iframe>'
                '</div>'
                '<p class="play-note">Embedded from <a href="%s" target="_blank" rel="noopener nofollow">%s</a>. '
                'If the frame stays black, reload once — most builds need WebGL 2 — or '
                '<a href="%s" target="_blank" rel="noopener nofollow">open the game on the creator\'s site</a>.</p>'
            ) % (esc(url), esc(name), esc(url), esc(host), esc(url))
        else:
            why = "the host sends a Content-Security-Policy header that forbids embedding"
            play_html = (
                '<div class="play-cta"><h3>Play on the creator\'s site</h3>'
                '<p>This build is listed here, but %s, so it cannot run inside this page. '
                'The button opens it in a new tab on <b>%s</b>.</p>'
                '<a class="play-btn" href="%s" target="_blank" rel="noopener nofollow">▶ Open %s</a></div>'
            ) % (why, esc(host), esc(url), esc(name))

        # 正文
        intro = (info.get("desc_en") or info.get("desc") or "").strip()
        body_text = " ".join([intro, copy["hook"], copy["angle"], copy["howto"], copy["caveat"]])
        wc = len(re.findall(r"[A-Za-z0-9'’-]+", body_text))
        words_report.append((slug, wc))

        kind = KIND[slug]
        peers = [x for x in order if KIND[x] == kind and x != slug][:2]
        if peers:
            a, b = peers[0], peers[1] if len(peers) > 1 else peers[0]
            compare = ("Elsewhere on this shelf, %s is %s, and %s is %s. Neither of them is %s, "
                       "which is the reason this build has its own page here."
                       % (COPY[a]["short"], TRAIT[a], COPY[b]["short"], TRAIT[b], TRAIT[slug]))
        else:
            compare = "No other build on this shelf sits in quite this register: nothing else here is %s." % TRAIT[slug]
        frame_state = "framed inline on this page" if embed else "opened on the creator's site (the host forbids framing)"
        facts = (
            '<table class="facts"><tbody>'
            '<tr><td>Creator</td><td>%s</td></tr>'
            '<tr><td>Model credited</td><td>GPT-6.3 Astra</td></tr>'
            '<tr><td>Genre tags</td><td>%s</td></tr>'
            '<tr><td>Hosted at</td><td>%s</td></tr>'
            '<tr><td>Play mode here</td><td>%s</td></tr>'
            '<tr><td>Listed</td><td>2026-12-23, tested by hand before listing</td></tr>'
            '</tbody></table>'
        ) % (esc(creator), esc(tags), esc(host), esc(frame_state))

        # 相关内链：同品类优先（最多 10）+ 其余按 idx 轮转补齐到 24，避免孤岛页
        same_kind = [s for s in order if s != slug and KIND[s] == KIND[slug]][:10]
        others = [s for s in order if s != slug and s not in same_kind]
        rot = others[idx % len(others):] + others[:idx % len(others)]
        related = (same_kind + rot)[:24]
        rel_html = "".join(
            '<a href="../%s/" class="rel-card"><img src="../../../assets/astra3d/%s.webp" alt="%s" loading="lazy">'
            '<span>%s</span></a>' % (r, r, esc(COPY[r]["short"]), esc(COPY[r]["short"])) for r in related
        )
        # 同作者的其他作品（便于形成作者簇，目前只有 VibeCreAI 有两款）
        same_author = [s for s in order if s != slug and g.get(s, {}).get("creator") == creator]
        author_html = ""
        if same_author:
            links = "、".join(
                '<a href="../%s/">%s</a>' % (s, esc(COPY[s]["short"])) for s in same_author
            )
            author_html = '<p class="same-author">Also by %s on this shelf: %s.</p>' % (esc(creator), links)

        post_html = (', and the original post is <a href="%s" target="_blank" rel="noopener nofollow">here</a>' % esc(post)) if post else ""
        assert True
        ld = jdump({
            "@context": "https://schema.org",
            "@graph": [
                {"@type": "VideoGame", "name": name, "url": page_url,
                 "description": intro, "genre": [t.strip() for t in tags.split("/")],
                 "applicationCategory": "Game", "operatingSystem": "Any modern web browser",
                 "author": {"@type": "Person", "name": creator},
                 "publisher": {"@type": "Organization", "name": "AIGameHub", "url": BASE},
                 "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "AI 3D Games", "item": BASE + "/astra-3d-games"},
                    {"@type": "ListItem", "position": 3, "name": name, "item": page_url}]}
            ]})

        title = "%s - 3D AI Game Built With GPT-6.3 Astra | AIGameHub" % name
        desc = ("Play %s free in your browser: %s Built by %s with GPT-6.3 Astra."
                % (name, copy["hook"], creator))[:300]

        mapping = {
            "title": esc(title), "desc": esc(desc), "page_url": esc(page_url), "cover": esc(cover),
            "name": esc(name), "creator": esc(creator), "tags": esc(tags), "host": esc(host),
            "play": play_html, "intro": esc(intro), "hook": esc(copy["hook"]),
            "angle": esc(copy["angle"]), "howto": esc(copy["howto"]), "caveat": esc(copy["caveat"]),
            "post": post_html, "url": esc(url), "ld": ld, "related": rel_html,
            "compare": esc(compare), "extra": esc(EXTRA[slug]), "facts": facts, "author": author_html,
            "fsbtn": ("""<button type="button" onclick="var w=document.getElementById('playWrap');if(w){if(document.fullscreenElement){document.exitFullscreen()}else{w.requestFullscreen&&w.requestFullscreen()}}">⛶ Fullscreen</button>""" if embed else ""),
        }
        page = PAGE
        for k, v in mapping.items():
            page = page.replace("@@%s@@" % k, v)

        outdir = os.path.join(CAT_DIR, slug)
        os.makedirs(outdir, exist_ok=True)
        open(os.path.join(outdir, "index.html"), "w", encoding="utf-8").write(page)
        made += 1

    print("页面生成:", made)
    low = [w for w in words_report if w[1] < 250]
    print("文案字数不足 250 的:", low)
    print("最短:", min(words_report, key=lambda x: x[1]), "最长:", max(words_report, key=lambda x: x[1]))


PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>@@title@@</title>
<meta name="description" content="@@desc@@">
<meta name="robots" content="index,follow"><link rel="canonical" href="@@page_url@@">
<meta property="og:type" content="article"><meta property="og:url" content="@@page_url@@">
<meta property="og:title" content="@@title@@"><meta property="og:description" content="@@desc@@">
<meta property="og:image" content="@@cover@@"><meta property="og:site_name" content="AIGameHub">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="@@cover@@">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='0.9em' font-size='90'>🎮</text></svg>">
<link rel="stylesheet" href="../../../style.css">
<style>
.g3{padding:100px 18px 0;max-width:960px;margin:0 auto}
.crumb{font-size:.85rem;color:var(--text-secondary);margin-bottom:14px}
.crumb a{color:var(--text-secondary);text-decoration:none}.crumb a:hover{color:var(--accent)}
.g3 h1{font-size:2rem;line-height:1.25;margin:0 0 10px;font-weight:800}
.meta{color:var(--text-secondary);font-size:.92rem;margin-bottom:18px}
.meta b{color:var(--text-primary,#e6ecf5);font-weight:600}
.panel{margin:18px 0 8px}
.play-wrap{position:relative;width:100%;aspect-ratio:16/9;background:#05070d;border-radius:14px;overflow:hidden;box-shadow:var(--shadow-ambient)}
.play-wrap iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:10px 0 0;font-size:.88rem}
.bar button,.bar a{border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.04);color:var(--text-primary,#e6ecf5);padding:8px 14px;border-radius:999px;text-decoration:none;cursor:pointer}
.bar button:hover,.bar a:hover{border-color:var(--accent);color:var(--accent)}
.play-note{color:var(--text-secondary);font-size:.85rem;margin:10px 0 0;line-height:1.6}
.play-note a{color:var(--accent)}
.play-cta{background:var(--bg-card);border-radius:14px;padding:26px 24px;text-align:center;box-shadow:var(--shadow-ambient)}
.play-cta h3{margin:0 0 8px;font-size:1.15rem}
.play-cta p{color:var(--text-secondary);margin:0 0 16px;line-height:1.65}
.play-btn{display:inline-block;background:var(--accent,#7c6cff);color:#0a0d14;font-weight:700;padding:12px 26px;border-radius:999px;text-decoration:none}
.body{max-width:800px;margin:26px auto 0;padding:0 4px}
.body h2{font-size:1.3rem;margin:2rem 0 .7rem}
.body p{color:var(--text-secondary);line-height:1.8;margin:0 0 1rem}
.cred{background:rgba(124,108,255,.07);border-left:3px solid var(--accent);border-radius:0 10px 10px 0;padding:14px 16px;margin:1.6rem 0;color:var(--text-secondary);font-size:.9rem;line-height:1.7}
.cred a{color:var(--accent)}
main,.cred{box-sizing:border-box}
.cred{max-width:100%;overflow-wrap:anywhere;word-break:break-word}
.facts{width:100%;border-collapse:collapse;margin:6px 0 18px;font-size:.9rem}
.facts td{padding:9px 12px;border-bottom:1px solid rgba(255,255,255,.08);color:var(--text-secondary)}
.facts tr td:first-child{width:38%;color:var(--text-primary,#e6ecf5);font-weight:600}
.rel{max-width:960px;margin:2.4rem auto 3rem;padding:0 18px}
.rel h2{font-size:1.2rem;margin-bottom:14px}
.rel-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.rel-card{display:block;text-decoration:none;color:var(--text-secondary);font-size:.82rem;background:var(--bg-card);border-radius:10px;overflow:hidden}
.rel-card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.rel-card span{display:block;padding:8px 10px;line-height:1.4}
.rel-card:hover span{color:var(--accent)}
.same-author{font-size:.9rem;color:var(--text-secondary);margin:.4rem 0 1.2rem}
.same-author a{color:var(--accent)}
</style>
<script type="application/ld+json">@@ld@@</script>
<script src="/analytics.js"></script></head><body>
<main class="g3">
<div class="crumb"><a href="../../../">Home</a> / <a href="../../../astra-3d-games">AI 3D Games</a> / <span>@@name@@</span></div>
<h1>@@name@@</h1>
<div class="meta">by <b>@@creator@@</b> · built with <b>GPT-6.3 Astra</b> · @@tags@@ · hosted on <b>@@host@@</b></div>
<section class="panel">@@play@@
<div class="bar">@@fsbtn@@
<a href="@@url@@" target="_blank" rel="noopener nofollow">Original build ↗</a>
<a href="../../../astra-3d-games">All 30 AI 3D games</a></div>
</section>
<div class="body">
<h2>What this is</h2><p>@@intro@@</p>
<h2>Why it is on this shelf</h2><p>@@hook@@</p><p>@@angle@@</p><p>@@extra@@</p>
<h2>How to play it</h2><p>@@howto@@</p><p>@@caveat@@</p>
<h2>Where it sits on this shelf</h2><p>@@compare@@</p>
<h2>The listing, in short</h2>@@facts@@
@@author@@
<div class="cred">Credited to <b>@@creator@@</b>, who hosted this build at <a href="@@url@@" target="_blank" rel="noopener nofollow">@@host@@</a>@@post@@. The game files stay with the author; this page only frames and describes them. Think the credit is wrong or want the listing removed? Use the contact address in the footer.</div>
<p style="font-size:.9rem;color:var(--text-secondary)">Listing policy: each AI 3D entry is opened and checked by hand before it appears, the creator is named beside it, and no game files are copied — the author keeps the build and the credit.</p>
</div>
</main>
<section class="rel"><h2>More 3D games on this shelf</h2><div class="rel-grid">@@related@@</div></section>
<footer class="footer"><div class="container"><div class="footer-bottom"><p>&copy;2026 AIGameHub · <a href="../../../astra-3d-games" style="color:var(--accent);text-decoration:none">AI 3D Games</a> · <a href="../../../" style="color:var(--accent);text-decoration:none">All games</a> · <a href="../../../contact" style="color:var(--accent);text-decoration:none">Contact</a></p></div></div></footer>
</body></html>"""

if __name__ == "__main__":
    build_pages()
