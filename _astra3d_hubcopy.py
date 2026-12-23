# -*- coding: utf-8 -*-
"""Astra3D 货架页（astra-3d-games.html）的子簇正文、FAQ 与跨分类入口卡。

结构对齐 Poki 的 3D 分类页：4 个带锚点的子簇 + 页尾问答 + 网格内插入跨分类入口卡。
所有事实来自 30 款游戏的实测记录与 _astra3d_copy2.py 里的事实段，不编造数据。
"""

# 四个子簇：锚点、标题、导语、段一、段二
CLUSTERS = [
    (
        "racing", "Racing and driving: twelve builds, four different jobs",
        "Twelve of the thirty builds on this shelf are racing games, and they are not competing for the same slot. "
        "Read them as four jobs: a sprint you finish once, a world you drive around, a room you race strangers in, "
        "and a stunt session you play for the pleasure of the physics.",
        "The sprints are the easiest to start with. <b>Formula Racer</b> is a floodlit Vegas night race built on a two-lap format, "
        "so a single mistake costs you the run; <b>Apex Run</b> goes the other way and wraps eight tracks into a thirty-two-race career with a "
        "progression you can follow. If you have five minutes rather than an evening, start with the career.",
        "For open worlds, <b>Grid Hour</b> loads in about the time it takes to read this paragraph — 3.5 MB, one map, a lobby, and a handling model "
        "that is competent rather than characterful — while <b>Veloce &middot; Dubai</b> extrudes 497 blocks of the real city from OpenStreetMap data, "
        "so the road network is right and the buildings are honest boxes. Rooms are where the shelf thins out: <b>FASTLANE</b> advertises 8 km of road "
        "and 100-player rooms with per-tire physics at 240 Hz, and the physics claim is worth testing personally — take a corner, lift mid-apex, "
        "and see whether the car rotates or snaps. Everything else in this cluster is a variation worth one session: "
        "<b>Ring Rush</b> uses Kathmandu's actual Ring Road as a circuit, <b>Citadel Downhill</b> is the WebGPU outlier, "
        "<b>Moto Riot</b> is Road Rash with chains in procedurally generated streets, <b>Knights on Bikes</b> turns jousting into motorway contact sport, "
        "<b>Hit and Run</b> is a Simpsons Hit &amp; Run remake with the layout and not the writing, and <b>Skyrift</b> is the one that was tuned for a thumb: "
        "auto-accelerate, a drift button where your thumb rests, twenty-nine minutes of build time behind it.",
    ),
    (
        "combat", "Shooters and combat: nine builds that ask for one more run",
        "Combat is the second-biggest group here, and the split is between builds that give you an arc and builds that give you a room. "
        "Both are legitimate; they just fail differently. An arc game with thin combat is boring, and a room game without escalation is furniture.",
        "The arc side is led by <b>VECTORFALL &mdash; Orbital Combat</b>: three enemy waves plus a finale, a cockpit HUD drawn entirely in code, shield and weapon "
        "and wave counter all legible at a glance. The feedback weight is missing — hits register without landing — but the loop is complete, which is rarer "
        "than it sounds. <b>POLAR SHIFT</b> runs eleven minutes and spends six percent of a generation quota on one map, bots and tactical pacing; "
        "<b>Stellar Rift</b> does the harder thing and hangs mission objectives on the shooting so the pace changes rather than just the backdrop.",
        "The room side is where you go for five minutes. <b>Gatefront Shooter</b> is tuned for the second attempt rather than the first — a steep wave curve, "
        "small enemy variety, so the skill is positioning. <b>Duskward</b> is a VFX stress test with combat thin enough that the creator clearly knows it, "
        "<b>Aegis Ironman</b> is a six-hour flight-suit demo where pitch, roll and altitude all respond and ground fire gives you a reason to stay high, "
        "and <b>Konoha Battle Arena</b> is a build log rather than a game — day 0 to day 30 with the roof-occlusion bug still visible, which is useful if you "
        "are learning the workflow. <b>SHIELDR 3D</b> is the one worth studying twice: the same shooter at 16-bit and in 3D, with a Blender pass in between, "
        "and the difference in silhouette design tells you why most code-only 3D characters read as prompt dumps. "
        "<b>Keyboard Skies</b> closes the cluster with fifteen lanes of keys at different heights — a visual pun turned into a parkour course.",
    ),
    (
        "open", "Open worlds and sandboxes: six builds with no scoreboard",
        "Sandboxes are the least reviewable thing on the shelf, because there is no win condition to measure. What you can measure is scope honesty: "
        "how much world the creator shipped, and whether the size was chosen or drifted into.",
        "<b>Great Tomorrow</b> is the biggest: an eighteen-hour build across four tools that produces a GTA-shaped city with good silhouettes, plausible streets "
        "and very little to do. Walk it once to see what the trade produces — the model writes glue code, the human supplies assets and rigs. "
        "<b>VibeCreAI: Mecha City Destruction</b> is the opposite decision: five prompts, a 1.4 MB city, destruction that breaks along pre-designed seams. "
        "Scripted collapse is what shipped games did for a decade; it just means nothing falls in a way the designer did not plan.",
        "<b>Aftershock</b> is a physics playground rather than a mission game — structural collapse, a grappling hook and custom maps, three separate toys in one box — "
        "and because its host forbids framing it opens on the creator's site instead of inside this page. <b>Blastyard</b> is the lightest build here at 2 MB and the "
        "best touch fit: tap to place, double-tap to detonate, twelve levels that teach the physics without grinding it. "
        "<b>Ocean Drive FM</b> is a mood build with a radio station, a sixty-second sprint for a scoreboard and 1v1 duels for a reason to load twice. "
        "<b>Rings of Cronus</b> spends 14 MB mostly on audio and turns Saturn's rings into a skate park with physics loose enough that you will find lines "
        "the creator did not intend — the good kind of bug in a skate game.",
    ),
    (
        "horror", "Horror and atmosphere: three builds that win on sound",
        "Only three horror builds made the shelf, and none of them scare you with enemy counts. Each one replaces the monster with a system: a clock, "
        "a pathfinder, or a camera. That is the more durable design, and it is also why all three reward headphones.",
        "<b>Last Train 0317</b> makes the clock the designer. Restore power, then the radio, then survive to 03:27, and every task costs time you do not have — "
        "a compact structure a bigger game would stretch over hours. Play the first run blind; the second run, with the route memorised, is a much smaller experience. "
        "<b>Exposure</b> runs real-time pathfinding instead of scripted triggers, so hiding works and being found feels earned, and the synthesised spatial audio means "
        "footsteps tell you where to run before the screen does. <b>Slop Hill: Morrow Quay</b> is the third idea again: photo mode, fog density, firelight on wet stone, "
        "a harbour that reads at a distance. The enemies are props; judge the scene.",
    ),
]

FAQ = [
    ("what-are-the-best-ai-3d-browser-games",
     "What are the best AI 3D browser games right now?",
     "The five we would hand to someone who only has ten minutes: <b>VECTORFALL</b> for a complete three-wave combat arc, <b>Grid Hour</b> for a racer that loads "
     "before you finish reading the title, <b>Gatefront Shooter</b> for a wave shooter built around the second attempt, <b>Last Train 0317</b> for a clock-driven "
     "survival loop, and <b>Blastyard</b> if you are on a phone. Add <b>Apex Run</b> if you want a career rather than a session."),
    ("play-on-phone",
     "Can I play these AI 3D games on a phone?",
     "Some, not most. <b>Skyrift</b> was designed for a thumb — auto-accelerate and a drift button under it. <b>Blastyard</b> supports tap to place and double-tap to "
     "detonate. <b>Grid Hour</b> is light enough to run on mobile hardware. The rest assume WASD or arrow keys plus a mouse, and on a phone you get whatever touch layer "
     "the creator added, which is sometimes a shrunken keyboard and nothing else."),
    ("really-ai",
     "Are these games really made by AI?",
     "Yes, and each page names the model and the creator: every build here credits GPT-6.3 Astra, and each creator published their own post and build log, which is linked "
     "from the game page. Some creators put Blender or a photo-reference pass in the loop — SHIELDR 3D and Aegis Ironman both did — so treat \"AI game\" as \"AI-assisted "
     "build\", not \"one prompt, no human\"."),
    ("why-another-site",
     "Why do some games open on another site instead of here?",
     "Because three of the thirty hosts send a Content-Security-Policy header with <code>frame-ancestors</code> limited to their own domain, which forbids any other site "
     "from framing them. Aftershock, Formula Racer and FASTLANE fall in that group; their cards open the creator's page in a new tab. We never copy the game files — the "
     "creator keeps the build and the credit."),
    ("free-no-account",
     "Is it free, and do I need an account?",
     "Free, and no account. Every build runs in a browser tab with no download and no launcher. The third-party hosts may show their own ads or ask for a login for online "
     "rooms, and we have no control over that — the page you land on belongs to the creator, not to us."),
    ("why-not-embed",
     "How were these thirty builds selected?",
     "We start from the public awesome-astra-gemini-games directory and the rpcx.io Astra collection, then open every link by hand. A build only lands here if it opens today, "
     "if it is genuinely 3D rather than 2.5D with parallax, and if the host permits viewing it outside its own domain. Dozens of impressive builds did not make it: "
     "chatgpt.site pages that send <code>X-Frame-Options: SAMEORIGIN</code>, hosts that block framing by CSP, and a handful that simply return a server error."),
]

XCAT = [
    ("action-games", "⚔️", "Action games", "416-build directory, filtered"),
    ("arcade-games", "🕹️", "Arcade games", "Instant-load classics"),
    ("casual-games", "🧩", "Casual and puzzle", "Under a second to open"),
    ("game-shots", "📱", "Game Shots", "Vertical feed, swipe to play"),
]
