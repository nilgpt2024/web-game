# -*- coding: utf-8 -*-
"""给 19 个 Game Shots 精选池里「空壳」游戏页补英文正文，并去掉 noindex。
- 只在 </body> 前插入 <section id="game-guide"> + <section id="related-games">
- 保持游戏本体 DOM 不动
- noindex,follow -> index,follow，并重写 meta description 为独立文案
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
GAMES = os.path.join(ROOT, "games")

SEC_STYLE = ("position:relative;z-index:2147483000;background:#0b1220;color:#d7e0ee;"
             "padding:44px 20px 56px;font:16px/1.75 system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;")
H2 = "margin:0 0 14px;font-size:22px;color:#fff"
P = "margin:0 0 14px"

C = {}

C["Action/Archery-3D"] = dict(
    name="3D Archery",
    desc="Play 3D Archery online free — a first-person target range where every shot is scored by where the arrow lands.",
    about=[
        "3D Archery is a browser target-shooting game rendered in real 3D: you stand on the range, look down the bow and try to place each arrow as close to the bullseye as you can. There is no menu grind and no tutorial — the page loads the range and hands you the bow.",
        "Because everything runs inside this page, a round takes seconds to start and you can close the tab whenever you like. It is a good fit for a quick break, and the scoring is strict enough that improving actually means improving.",
    ],
    how="Aim with the mouse and shoot when the sight sits on the target. Each arrow is scored by where it lands, so steady aim beats fast clicking. The range keeps your arrows on target, so you can read the grouping and correct your next shot.",
    tips=[
        "Aim small, miss small: pick one point on the target and put the sight on it.",
        "Shoot after the sight settles — a moving crosshair throws the arrow wide.",
        "Look at where your last arrow landed and adjust by that margin instead of starting over.",
        "Slow down between shots; the score rewards placement, not speed.",
    ],
    faq=[("Is 3D Archery free to play?", "Yes — the full game runs in your browser with no payment, no sign-up and no download."),
         ("Does it need a mouse?", "Yes, aiming is done with the pointer. On a laptop trackpad it still works, but a mouse gives finer control."),
         ("Can I play it on a phone?", "It loads on mobile browsers, though the small screen makes precise aiming harder than on a desktop.")])

C["Action/Ink-Raiders"] = dict(
    name="Ink Raiders",
    desc="Play Ink Raiders online free — a 60-second 3D arena where you spray ink across the floor, rack up kills and survive the timer.",
    about=[
        "Ink Raiders drops you into a small 3D arena with a 60-second clock and one job: cover the floor in ink and take out whatever is moving. The HUD tracks your ink coverage percentage, your kill count and the time left, so every run gives you a score you can try to beat next round.",
        "Runs are deliberately short. You start, you push for coverage, the timer ends, and you are back at the start screen — which is what makes it easy to play a few rounds in a row without committing to a long session.",
    ],
    how="Move with WASD or the arrow keys, aim with the mouse and fire to splat ink. A dash button gives you a short burst of speed for escapes and repositioning. On touch screens an on-screen stick and dash button replace the keyboard.",
    tips=[
        "Sweep the arena in lanes instead of circling one spot — coverage is scored over the whole floor.",
        "Save the dash for the moment something closes in; it has a short cooldown.",
        "Fire while moving: standing still costs coverage time.",
        "Watch the timer in the last ten seconds and spend them painting empty corners.",
    ],
    faq=[("Is Ink Raiders free?", "Yes — free to play in the browser, no download and no account."),
         ("How long is a round?", "One minute. The timer on the HUD counts down from 60 seconds."),
         ("Does it work on mobile?", "Yes, touch controls (stick plus dash) appear automatically on phones and tablets.")])

C["Action/Odyssey-Voyage"] = dict(
    name="Odyssey Voyage",
    desc="Play Odyssey Voyage online free — a 3D exploration run where you collect eight relays against the clock.",
    about=[
        "Odyssey Voyage is a 3D exploration game built around a simple objective: collect the eight relays scattered across the map before the clock runs out. The HUD keeps a live count of relays found and the time elapsed, so the route you take is the whole game.",
        "It runs directly in the browser with no install, which makes it an easy one to open for a short session. The map rewards a little planning — charging straight at the nearest relay usually wastes the time you need for the last two.",
    ],
    how="Move through the 3D world with the keyboard and use the dash ability to cross open ground quickly. Find each relay and touch it to collect it; the counter at the top of the screen tells you how many are left and how long you have been going.",
    tips=[
        "Scout the layout first — relays are spread out, so a route beats a sprint.",
        "Use dash on the long gaps, not on short hops.",
        "Pick up the relays that sit furthest apart early, while your time budget is healthiest.",
        "If you finish with time left, run the map again for a faster clear.",
    ],
    faq=[("Is Odyssey Voyage free?", "Yes — it plays in the browser at no cost, with no download or sign-up."),
         ("How many relays are there?", "Eight per run, tracked by the relay counter on the HUD."),
         ("Is there a time limit?", "The HUD runs a timer; the objective is to collect all eight relays as fast as you can.")])

C["Arcade/Getting-Up-Here"] = dict(
    name="Getting Up Here",
    desc="Play Getting Up Here online free — a physics climbing game about hauling yourself up a mountain of discarded things.",
    about=[
        "Getting Up Here is a climbing game with a physical body: you do not walk up the mountain, you throw, grip and swing your way up it. The mountain itself is built from discarded objects, and the interface is styled like a weathered expedition journal with a fall counter that keeps an honest record of your attempts.",
        "It is a slow, deliberate game rather than a reflex test. Most progress comes from reading the next hold and committing to a jump you can actually recover from.",
    ],
    how="Use the movement controls to jump and grab, and keep your momentum under control — the body obeys physics, so overshooting a ledge usually means a fall. Every fall is counted on the HUD, and reaching the summit ends the climb.",
    tips=[
        "Plan two holds ahead; the mountain does not forgive a blind jump.",
        "Short hops are safer than full-power jumps on narrow ledges.",
        "Use the fall counter as a progress signal — fewer falls per height means you are reading the route better.",
        "Rest on wide platforms and reset your angle before the next section.",
    ],
    faq=[("Is Getting Up Here free?", "Yes — free in the browser, no download, no account."),
         ("Is it hard?", "It is a physics climbing game, so it takes patience. The fall counter is there to make retries part of the loop rather than a failure."),
         ("Does it work on mobile?", "It loads on phones and tablets, though fine control is easier with a keyboard or a mouse.")])

C["Arcade/Scatter"] = dict(
    name="Scatter",
    desc="Play Scatter online free — a maze arcade game with a visible ghost AI, three lives and a rising level count.",
    about=[
        "Scatter is a maze arcade game built around one idea: the ghost AI is made visible. Instead of opaque chasing, the game shows you the patterns the ghosts follow, so survival becomes a matter of reading the routes rather than memorising them.",
        "The HUD carries score, best score, level and lives. Levels get denser as you go, and losing all three lives ends the run — which keeps sessions short and makes each clear feel earned.",
    ],
    how="Move through the maze with the arrow keys, WASD, or a swipe on touch screens. Clear the collectibles in each maze to finish the level while avoiding the ghosts; press Space or tap to start.",
    tips=[
        "Learn one ghost's loop at a time — the visible AI is the whole point of the game.",
        "Keep a route back to the open lanes before you commit to a dead end.",
        "Bank a level early rather than farming the last few dots with three ghosts nearby.",
        "Watch the level counter: each new level tightens the maze, so re-read it before moving.",
    ],
    faq=[("Is Scatter free to play?", "Yes — it runs in the browser with no cost, no sign-up and no install."),
         ("How many lives do I get?", "Three per run, shown on the HUD next to your score."),
         ("Can I play on a phone?", "Yes, swipe controls are supported alongside keyboard input.")])

C["Arcade/Void"] = dict(
    name="VOID",
    desc="Play VOID online free — swallow everything that fits, grow without end, and climb from streets to stars.",
    about=[
        "VOID is a growth game with a rule that keeps it interesting: you can only eat what fits inside you. Start in the city swallowing small things, and every meal makes you bigger — which unlocks bigger targets and, eventually, the whole world and the cosmos.",
        "Four stages move the scale of the game: City, Land, World and Cosmos. The pacing comes from that constraint, not from a timer, so a good run is one where you never bite off more than your current size can handle.",
    ],
    how="Move with the mouse or with WASD and the arrow keys. Touch anything smaller than you to swallow it and grow; anything larger is a wall you have to go around. The four stages unlock as your size increases.",
    tips=[
        "Eat in clusters — density beats distance when you are small.",
        "Check the size difference before touching a target; equal-sized objects are usually dangerous.",
        "Clear an area fully before moving to the next stage's targets.",
        "When you feel stuck, look for the small things you skipped rather than the big ones you cannot eat yet.",
    ],
    faq=[("Is VOID free?", "Yes — it plays free in the browser with no download or account."),
         ("How many stages are there?", "Four: City, Land, World and Cosmos."),
         ("What are the controls?", "Mouse movement, or WASD / arrow keys on a keyboard.")])

C["Arcade/ellars"] = dict(
    name="Ellars",
    desc="Play Ellars online free — a physics platformer where you collect scattered parts against a running timer.",
    about=[
        "Ellars is a physics platformer with a collecting objective: gather the scattered parts on each level before the timer runs out. Levels are built from moving platforms and loose physics objects, so the challenge is routing rather than raw speed.",
        "The HUD tracks time left and parts collected, and there is a reshuffle option when a level's layout turns awkward. It is the kind of arcade game that rewards a second attempt more than a first.",
    ],
    how="Move and jump with the keyboard or the on-screen controls, collect every part on the level, and reach the exit before the clock hits zero. If the layout traps you, use reshuffle instead of restarting.",
    tips=[
        "Clear the parts nearest the exit last — that is where the timer usually kills a run.",
        "Use reshuffle when an object blocks the only route instead of burning the clock on it.",
        "Move in one direction per sweep; doubling back costs more than it saves.",
        "Watch the parts counter, not the level art — it tells you exactly what is left.",
    ],
    faq=[("Is Ellars free to play?", "Yes — free in the browser, no install and no sign-up."),
         ("Is there a timer?", "Yes, each level runs against a countdown shown on the HUD."),
         ("What does Reshuffle do?", "It re-arranges the level's layout so you can escape an awkward arrangement without restarting the run.")])

C["Astra/Dual-Realms"] = dict(
    name="Dual Realms",
    desc="Play Dual Realms online free — an AI-generated side-scroller where you switch between two realms to solve each stretch of the level.",
    about=[
        "Dual Realms is a side-scrolling action game built around a dual-realm switch: the same stretch of level exists in two states, and progress depends on flipping between them. Obstacles that block you in one realm are usually a route in the other.",
        "It is one of the AI-generated titles on AIGameHub, and it plays in the browser with joystick-style movement, two skill buttons and a chapter structure that introduces the mechanic before it starts to punish you.",
    ],
    how="Move with the joystick or keyboard and use the two skill buttons for attacks. Switch realms when a path is blocked; each chapter is built around a different combination of the two.",
    tips=[
        "When a wall looks impossible, switch realm before trying to jump it.",
        "Learn what each skill does against the enemies in that chapter — they are not interchangeable.",
        "Switch realms mid-jump: the change carries your momentum into the other layer.",
        "Replay a chapter once you know the layout; the second clear is usually much faster.",
    ],
    faq=[("Is Dual Realms free?", "Yes — it runs free in the browser with no download or account."),
         ("What makes it different?", "The dual-realm switch: the level changes depending on which realm you are in."),
         ("Does it work on phones?", "Yes, joystick and skill buttons are available as touch controls.")])

C["Astra/Last-Beacon"] = dict(
    name="Last Beacon",
    desc="Play Last Beacon online free — a 3D island tower defense where you build turrets, link the power grid and hold the line.",
    about=[
        "Last Beacon is a 3D tower defense game on an island: you place turrets, wire them into a power grid and upgrade the defences that are actually earning their keep. The grid is the twist — a strong turret with no power is a decoration.",
        "Runs are about surviving waves with a limited budget, so the interesting decisions are where the power goes and which lane you let fall back. It plays in the browser in real 3D, with no install.",
    ],
    how="Place turrets along the approach lanes, connect them to the power grid, then upgrade what the waves are actually hitting. Between waves you spend what you earned, and the round ends when the beacon falls.",
    tips=[
        "Power the turrets on the busiest lane first; coverage without power is wasted money.",
        "Upgrade one strong tower instead of spreading three weak ones across the island.",
        "Watch which lane leaks, not which lane has the most towers.",
        "Leave a small reserve for the wave that arrives right after an upgrade.",
    ],
    faq=[("Is Last Beacon free?", "Yes — free to play in the browser, no download and no sign-up."),
         ("What is the power grid?", "Turrets have to be linked to power to fire; the grid is the constraint that shapes your base layout."),
         ("Is it playable on mobile?", "It loads on phones and tablets, though placing and upgrading is easier on a larger screen.")])

C["Casual/Fishing"] = dict(
    name="PLUMB",
    desc="Play PLUMB online free — an ocean survival game about staying fed and keeping the light on while adrift.",
    about=[
        "PLUMB is a survival game set adrift at sea: you fish, you cook what you catch, and you try to keep the light burning before the dark takes the boat. Days accumulate on the HUD, hunger does not stop, and every so often you get a chance to buy an upgrade that makes the next stretch survivable.",
        "It is a slow-burn casual game rather than an action title. The tension comes from resource decisions — spending the day fishing or patching the boat, saving food or eating it now.",
    ],
    how="Fish to build a food supply, eat to keep hunger down, and keep an eye on the light and the day counter. Upgrades bought along the way change what you can survive next.",
    tips=[
        "Stock food before you spend a day on repairs; hunger is the deadline you cannot move.",
        "Buy upgrades that reduce a repeated cost rather than ones that only help once.",
        "Watch the light first — running out of it ends the run faster than hunger does.",
        "Keep one day of reserve food at all times.",
    ],
    faq=[("Is PLUMB free to play?", "Yes — free in the browser, no account, no download."),
         ("Is it a timed game?", "There is no hard timer; survival is driven by hunger, light and the day counter."),
         ("Can I play it on a phone?", "Yes, it is built for touch and works on mobile browsers.")])

C["Casual/Number-Guess"] = dict(
    name="Number Guess",
    desc="Play Number Guess online free — a daily number puzzle with higher/lower feedback and a stats ladder.",
    about=[
        "Number Guess is a daily logic puzzle in the spirit of word-guessing games, but with digits: you are told whether the secret number is higher or lower than your guess, and you narrow it down from there. A daily puzzle, a ladder of attempts and a stats panel keep score across sessions.",
        "The appeal is in the deduction, not the speed. Because the feedback is binary, a good player wins by halving the range every time instead of guessing wildly.",
    ],
    how="Enter a number, submit it, and read the feedback: HIGHER THAN or LOWER THAN tells you which half of the range you keep. Continue until you hit the exact value.",
    tips=[
        "Guess the midpoint of the whole range first; every answer halves what is left.",
        "Keep the current range in your head rather than re-reading the history each turn.",
        "Do not guess around your last number — jump to the middle of the remaining range.",
        "Play the daily puzzle for a streak; the stats panel rewards consistency.",
    ],
    faq=[("Is Number Guess free?", "Yes — free in the browser, no download and no sign-up."),
         ("Is there a daily puzzle?", "Yes, a daily round is available alongside free play, with stats tracked across attempts."),
         ("What feedback do I get?", "Whether the secret number is higher or lower than your guess.")])

C["Casual/bubble-pop"] = dict(
    name="Bubble Pop",
    desc="Play Bubble Pop online free — a level-based bubble game where clearing the board unlocks the next round.",
    about=[
        "Bubble Pop is a level-based casual game: pop the bubbles, clear the board and move to the next round. It is deliberately light — a play button, a score bar, a win or lose screen and a next button — so it works as a two-minute break rather than a long campaign.",
        "Each level adds a little more to clear, which is where the pacing comes from. Miss the objective and you get a replay option instead of being sent back to the start.",
    ],
    how="Tap or click bubbles to pop them and clear the level's objective before the round ends. Winning unlocks the next level; losing offers a replay of the same one.",
    tips=[
        "Work from the densest cluster outward — bubbles that break neighbours are worth more.",
        "Do not chase single bubbles while a group is still intact.",
        "Use the replay on a hard level to learn its layout instead of rushing it.",
        "Keep an eye on the score bar; it tells you how much of the objective is left.",
    ],
    faq=[("Is Bubble Pop free to play?", "Yes — free in the browser with no download or account."),
         ("How do levels work?", "Clear the round's objective to unlock the next level; losing gives you a replay of the same round."),
         ("Can I play it on mobile?", "Yes, it is a tap-driven game built to work on phones.")])

C["Casual/candy-crusher"] = dict(
    name="Candy Crusher",
    desc="Play Candy Crusher online free — swap and match sweets, trigger specials and survive the 60-second round.",
    about=[
        "Candy Crusher is a match-3 game with a 60-second survival framing: swap adjacent sweets to line up three or more, clear the target count before the round ends, and use special pieces when the board gets stuck. The HUD tracks score and how much of the target is left.",
        "Specials are the real skill layer. A plain swap clears three; a well-placed special clears a column and sets up the next cascade, which is where the big scores come from.",
    ],
    how="Swap two neighbouring sweets to make a line of three or more, then let the board refill. Reach the target before the 60 seconds are up; special pieces appear from bigger matches and clear far more than a plain three.",
    tips=[
        "Look for moves that create a special rather than the first available three.",
        "Clear from the bottom when the board is crowded — it cascades more.",
        "Save specials for the moment the target count stalls.",
        "Do not waste the last seconds on single matches when a cascade is available.",
    ],
    faq=[("Is Candy Crusher free?", "Yes — free to play in the browser, no account, no install."),
         ("How long is a round?", "60 seconds, with a target count shown on the HUD."),
         ("Does it work on a phone?", "Yes, swapping is done by dragging, which suits touch screens.")])

C["Puzzle/Blind-Crest"] = dict(
    name="Blind Crest",
    desc="Play Blind Crest online free — a logic puzzle where every piece you place has to satisfy the rule it answers to.",
    about=[
        "Blind Crest is a rule-based logic puzzle: you are given a pen, a board and a single question — does the road obey it? Each placement has to satisfy the constraints the level sets, and the board only accepts a layout that does.",
        "There is no timer pressure and no score to chase. The loop is place, check, undo, and the ghost of your last attempt stays visible so you can see why the layout failed.",
    ],
    how="Place and adjust pieces on the board so the route satisfies the level's rule. Use undo rather than restart when a single piece is wrong; a ghost of the previous state shows what changed.",
    tips=[
        "Read the rule before placing anything; most failed boards come from solving the wrong puzzle.",
        "Change one piece at a time so you can tell which change fixed the board.",
        "Use the ghost overlay to compare your attempt with the last state.",
        "When stuck, check the ends of the route first — they constrain more than the middle.",
    ],
    faq=[("Is Blind Crest free?", "Yes — it plays free in the browser, no download, no sign-up."),
         ("Is it timed?", "No, there is no timer; the game is about satisfying the rule, not speed."),
         ("Does it work on mobile?", "It loads on phones, though a larger screen makes the board easier to read.")])

C["Puzzle/Fathom"] = dict(
    name="FATHOM",
    desc="Play FATHOM online free — a word puzzle set in the deep, built around ocean vocabulary and pressure.",
    about=[
        "FATHOM is a word puzzle with an ocean setting: the vocabulary runs from brine and coral to sonar and the abyss, and the game leans on that register for its theme as well as its word bank.",
        "It is a puzzle of recall under a little pressure rather than an action game. Sessions are short, the interface is quiet, and the difficulty comes from the words themselves rather than from speed.",
    ],
    how="Work through the level's word puzzles using the letters and clues on screen. Longer words unlock as the board clears, so start with what the clue makes obvious.",
    tips=[
        "Start with the words the clue states plainly, not the longest one.",
        "Keep ocean vocabulary in mind — the word bank leans nautical.",
        "Leave the longest word for last; by then the remaining letters narrow it down.",
        "If a word will not resolve, re-read the clue rather than reshuffling letters.",
    ],
    faq=[("Is FATHOM free to play?", "Yes — free in the browser with no download and no account."),
         ("Is it a timed game?", "No hard timer; it is a word puzzle, so the constraint is the puzzle itself."),
         ("Can I play it on a phone?", "Yes, it is laid out for touch screens.")])

C["Puzzle/math-quest"] = dict(
    name="Math Quest",
    desc="Play Math Quest online free — a timed maths puzzle where clearing tiles earns score before the clock runs out.",
    about=[
        "Math Quest turns arithmetic into a tile puzzle: solve the problems on the board to clear tiles, build a score and finish the level before the time runs out. Score and time left both sit on the HUD, so you can see the trade-off between accuracy and pace.",
        "It is a good fit for a short session because levels are self-contained: one board, one clock, one score. Get it wrong and you lose time, not a life.",
    ],
    how="Solve the arithmetic shown on the tiles and clear them before the level timer reaches zero. Each cleared tile adds to the score; finishing the board completes the level.",
    tips=[
        "Read the whole board before answering — some tiles are quicker than the one you looked at first.",
        "Accuracy first: a wrong answer costs more time than a slow correct one.",
        "Clear tiles near the end of the clock first if they are simple.",
        "Replay a level to raise the score once you know the board.",
    ],
    faq=[("Is Math Quest free?", "Yes — free to play in the browser, no install, no sign-up."),
         ("Is there a timer?", "Yes, each level runs against a countdown shown on the HUD."),
         ("Does it work on mobile?", "Yes, answers are tapped in, which works well on a phone.")])

C["Puzzle/shape-fitter"] = dict(
    name="Shape Fitter",
    desc="Play Shape Fitter online free — drag shapes into matching outlines before the timer and mistake limit run out.",
    about=[
        "Shape Fitter is a matching puzzle with two constraints: a timer and a mistake limit. You drag circles, squares, triangles and hexagons onto the matching outlines, and the level ends if you miss too often or run out of time.",
        "It is simple by design, and the difficulty comes from the number of pieces on the board rather than from hidden rules — which makes it easy to pick up and easy to play in short bursts.",
    ],
    how="Drag each shape to its matching outline. Place them accurately: too many mistakes ends the level, and the timer keeps running either way.",
    tips=[
        "Sort by shape first: do all the circles, then the squares.",
        "Drag from the centre of the piece so the drop lands where you expect.",
        "Leave the hexagons for last; they have fewer matching slots and are easier to spot when the board is emptier.",
        "Do not rush the drop — a misplace costs a mistake and time.",
    ],
    faq=[("Is Shape Fitter free to play?", "Yes — free in the browser, no download or account."),
         ("What ends a level?", "Running out of time or making too many mistakes."),
         ("Can I play it on a phone?", "Yes, it is a drag-and-drop game built for touch.")])

C["Puzzle/signal-circuit"] = dict(
    name="Signal Circuit",
    desc="Play Signal Circuit online free — rotate straight and corner pieces to route the signal before the clock stops.",
    about=[
        "Signal Circuit is a routing puzzle: you rotate straight and corner pieces on a board until the signal reaches its destination. The twist is that every piece is already placed — you are only allowed to turn it, so the solution is an arrangement, not a layout.",
        "It is a quiet puzzle with a timer, which means the pressure comes from scanning the board quickly rather than from reflexes. Each level adds more pieces to the chain.",
    ],
    how="Rotate the pieces on the board until the signal flows from the start point to the end without breaking. Rotating is the only move; the pieces cannot be moved to new squares.",
    tips=[
        "Trace the path backwards from the destination — it narrows the search faster.",
        "Fix the corner pieces first; straights follow from them.",
        "Look for pieces with only one valid orientation and lock those in first.",
        "Do not rotate pieces you have not traced yet — each rotation costs time.",
    ],
    faq=[("Is Signal Circuit free?", "Yes — free to play in the browser, no install, no sign-up."),
         ("Can I move pieces?", "No, you can only rotate them, which is what makes it a routing puzzle."),
         ("Is it timed?", "Yes, each level has a countdown.")])

C["Puzzle/words-of-wonder"] = dict(
    name="Words Of Wonder",
    desc="Play Words Of Wonder online free — collect letters, dodge what is chasing you and finish the word puzzle in 60 seconds.",
    about=[
        "Words Of Wonder mixes a word puzzle with a 60-second survival round: you collect letters and items while avoiding what is chasing you, then complete the word to clear the puzzle. The HUD calls out PERFECT, GREAT and NICE as you chain progress, and a TIME UP screen ends the round.",
        "The two halves pull in different directions — collecting letters means moving into danger — which is where the game gets its tension.",
    ],
    how="Move around the field, collect the letters and items you need, and stay clear of enemies. Complete the word before the 60 seconds are up to clear the puzzle.",
    tips=[
        "Collect in a loop around the edges rather than straight through the middle.",
        "Read which letters you still need before moving; wandering wastes the clock.",
        "Take the safe item first when an enemy is close — a lost round costs more than a slow one.",
        "Chain the easy letters early to build the PERFECT/GREAT streak feedback.",
    ],
    faq=[("Is Words Of Wonder free?", "Yes — free in the browser with no download and no account."),
         ("How long is a round?", "60 seconds per puzzle, ending with a time-up screen."),
         ("Does it work on mobile?", "Yes, movement is handled by dragging on a touch screen.")])

SEC = '<section id="game-guide" style="%s">\n  <div style="max-width:760px;margin:0 auto">\n' % SEC_STYLE


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def build(slug, c):
    cat = slug.split("/")[0]
    name = c["name"]
    out = [SEC]
    out.append('<h2 style="margin:0 0 14px;font-size:26px;line-height:1.3;color:#fff">About %s Online</h2>' % esc(name))
    for p in c["about"]:
        out.append('<p style="%s">%s</p>' % (P, esc(p)))
    out.append('<h2 style="%s">How to play</h2>' % H2)
    out.append('<p style="%s">%s</p>' % (P, esc(c["how"])))
    out.append('<h2 style="%s">A few tips</h2>' % H2)
    out.append('<ul style="margin:0 0 14px;padding-left:22px">')
    for t in c["tips"]:
        out.append('<li style="margin-bottom:6px">%s</li>' % esc(t))
    out.append('</ul>')
    out.append('<h2 style="%s">Frequently asked</h2>' % H2)
    for q, a in c["faq"]:
        out.append('<h3 style="margin:16px 0 6px;font-size:17px;color:#fff">%s</h3>' % esc(q))
        out.append('<p style="%s">%s</p>' % (P, esc(a)))
    out.append('</div>\n</section>\n')

    # 相关游戏：同分类里已经可收录的 4 个页面
    rel = []
    cdir = os.path.join(GAMES, cat)
    if os.path.isdir(cdir):
        for nm in sorted(os.listdir(cdir)):
            if nm == slug.split("/")[1]:
                continue
            p = os.path.join(cdir, nm, "index.html")
            if not os.path.exists(p):
                continue
            head = open(p, encoding="utf-8", errors="ignore").read(30000)
            if re.search(r'name=["\']robots["\'][^>]*content=["\'][^"\']*noindex', head, re.I):
                continue
            t = re.search(r"<title>(.*?)</title>", head, re.S)
            rel.append((nm, t.group(1).strip() if t else nm))
            if len(rel) >= 4:
                break
    if rel:
        out.append('<section id="related-games" style="position:relative;z-index:2147483000;background:#0b1220;color:#d7e0ee;'
                   'padding:8px 20px 44px;font:16px/1.7 system-ui,-apple-system,\'Segoe UI\',Roboto,Arial,sans-serif;'
                   'border-top:1px solid #1b2639"><div style="max-width:760px;margin:0 auto">'
                   '<h2 style="margin:0 0 14px;font-size:20px;color:#fff">More %s games on AIGameHub</h2>'
                   '<ul style="margin:0;padding-left:22px">' % cat.lower())
        for nm, title in rel:
            out.append('<li style="margin-bottom:8px"><a href="/games/%s/%s/" style="color:#8ab4ff;text-decoration:none">%s</a></li>'
                       % (cat, nm, esc(title)))
        out.append('</ul></div></section>\n')
    return "".join(out)


def main():
    changed = []
    for slug, c in C.items():
        p = os.path.join(GAMES, slug, "index.html")
        if not os.path.exists(p):
            print("MISSING", slug)
            continue
        src = open(p, encoding="utf-8").read()
        if 'id="game-guide"' in src:
            print("SKIP(already)", slug)
            continue
        # noindex -> index,follow
        src2 = re.sub(r'<meta\s+name="robots"\s*content="noindex,\s*follow"\s*/?>',
                      '<meta name="robots" content="index,follow">', src, count=1)
        if src2 == src:
            src2 = re.sub(r'name="robots"content="noindex, follow"',
                          'name="robots" content="index,follow"', src, count=1)
        # 独立 meta description
        src2 = re.sub(r'<meta name="description" content="[^"]*"',
                      '<meta name="description" content="%s"' % esc(c["desc"]), src2, count=1)
        block = build(slug, c)
        if "</body>" not in src2:
            print("NO BODY", slug); continue
        src2 = src2.replace("</body>", block + "</body>", 1)
        open(p, "w", encoding="utf-8").write(src2)
        changed.append((slug, len(src), len(src2)))
    print("written:", len(changed))
    for s, a, b in changed:
        print("  %-28s %6d -> %6d (+%dKB)" % (s, a, b, (b - a) // 1024))


if __name__ == "__main__":
    main()
