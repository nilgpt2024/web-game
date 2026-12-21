// Cloudflare Pages catch-all —— 按主机名分发。
// 域名架构：game.suipce.com = 游戏正典，suipce.com = 门户（game + tools + codefilm 三站入口），tools.suipce.com 独立项目。
//
// 为什么用 Function 而不是 _redirects 的 host 规则：
// Pages 的 _redirects 只按 path 匹配，source 里写绝对 host（如 https://suipce.com/）不会生效，
// 因此门户域的根重写与旧路径 301 统一在这里处理。
//
// 已删除游戏的下线处理也放在这里：_redirects 的规则数量有上限（实测到第 100 条后不再生效），
// 而本站累计下线的游戏超过 60 个，用一张表在这里匹配更可靠，也覆盖 /play/ 之类的子路径。

const PORTAL_HOST = "suipce.com";
const GAME_HOST = "game.suipce.com";

// 已下线游戏 → 兜底页面。键为 /games/{分类}/{slug}，不含结尾斜杠。
const GONE = {
  // 第一轮：经典简单游戏
  "/games/Puzzle/2048": "/puzzle-games",
  "/games/Puzzle/Klotski": "/puzzle-games",
  "/games/Puzzle/Minesweeper": "/puzzle-games",
  "/games/Puzzle/Sudoku": "/puzzle-games",
  "/games/Puzzle/Wordle": "/puzzle-games",
  "/games/Puzzle/memory": "/puzzle-games",
  "/games/Puzzle/memory-cards": "/puzzle-games",
  "/games/Puzzle/Memory-Match": "/puzzle-games",
  "/games/Puzzle/Sliding-Puzzle-Game": "/puzzle-games",
  "/games/Puzzle/Alphabet": "/puzzle-games",
  "/games/Action/Breakout": "/action-games",
  "/games/Action/Flappy-Bird": "/action-games",
  "/games/Action/Ping-Pong": "/action-games",
  "/games/Action/Shape-Clicker": "/action-games",
  "/games/Action/Reaction-Test": "/action-games",
  "/games/Action/aim-trainer": "/action-games",
  "/games/Action/doodle-jump": "/action-games",
  "/games/Arcade/Snake": "/arcade-games",
  "/games/Arcade/Tetris": "/arcade-games",
  "/games/Arcade/Pong": "/arcade-games",
  "/games/Arcade/pong-lite": "/arcade-games",
  "/games/Arcade/curve-snake": "/arcade-games",
  "/games/Arcade/flappy": "/arcade-games",
  "/games/Arcade/Doodle-Jump-Game": "/arcade-games",
  "/games/Board/Tic-Tac-Toe": "/board-games",
  "/games/Casual/ultimatetictactoe": "/casual-games",
  "/games/Board/Rock-Paper-Scissors": "/board-games",
  "/games/Board/snake-and-ladder": "/board-games",
  "/games/Memory/Color-Match": "/casual-games",
  "/games/Memory/Match-Pairs": "/casual-games",
  "/games/Memory/Memory-Card": "/casual-games",
  "/games/Memory/Simon-Says": "/casual-games",
  "/games/Casual/Quiz": "/casual-games",
  "/games/Casual/reaction-time": "/casual-games",
  "/games/Typing/Hangman": "/casual-games",
  "/games/Typing/Word-Rain": "/casual-games",
  // 第二轮：经典棋牌与打字
  "/games/Board/Connect-Four": "/board-games",
  "/games/Board/Blackjack": "/board-games",
  "/games/Board/Checkers": "/board-games",
  "/games/Board/Poker": "/board-games",
  "/games/Board/Battleship": "/board-games",
  "/games/Board/Backgammon": "/board-games",
  "/games/Board/Chess": "/board-games",
  "/games/Board/Freecell": "/board-games",
  "/games/Board/8-Ball": "/board-games",
  "/games/Board/Crazy-Eights": "/board-games",
  "/games/Board/Ludo": "/board-games",
  "/games/Board/Yahtzee": "/board-games",
  "/games/Board/Gomoku": "/board-games",
  "/games/Board/Reversi": "/board-games",
  "/games/Board/Solitaire": "/board-games",
  "/games/Board/Mahjong-Connect": "/board-games",
  "/games/Board/go": "/board-games",
  "/games/Board/mahjong": "/board-games",
  "/games/Board/mancala": "/board-games",
  "/games/Board/othello": "/board-games",
  "/games/Board/senet": "/board-games",
  "/games/Board/carrom": "/board-games",
  "/games/Board/Mahjong-Solitaire-Game": "/board-games",
  "/games/Board/Pomax-Mahjong": "/board-games",
  "/games/Typing/MonkeyType": "/casual-games",
  "/games/Typing/Speed-Typing": "/casual-games",
  "/games/Typing/Type-Master": "/casual-games",
  "/games/Typing/Typing-Speed-Challenge": "/casual-games",
  "/games/Typing/typing-race": "/casual-games",
  "/games/Typing/Typing-Game": "/casual-games",
  // 第三轮：2D 经典复刻 / 传统休闲（无 AI 署名）
  "/games/Puzzle/Jigsaw-Puzzle": "/puzzle-games",
  "/games/Puzzle/Maze-Escape": "/puzzle-games",
  "/games/Puzzle/Spot-Difference": "/puzzle-games",
  "/games/Puzzle/Tilting-Maze": "/puzzle-games",
  "/games/Puzzle/Tangram": "/puzzle-games",
  "/games/Puzzle/Sunjing-Puzzles": "/puzzle-games",
  "/games/Puzzle/Cialdini-Persuasion-Lab": "/puzzle-games",
  "/games/Puzzle/Animals": "/puzzle-games",
  "/games/Puzzle/CityMaker": "/puzzle-games",
  "/games/Action/Archery": "/action-games",
  "/games/Action/Emoji-Catcher": "/action-games",
  "/games/Action/Fruit-Slicer": "/action-games",
  "/games/Action/Insect-Catch": "/action-games",
  "/games/Action/Piano-Tiles": "/action-games",
  "/games/Action/Whack-A-Mole": "/action-games",
  "/games/Action/Dodge-Game": "/action-games",
  "/games/Action/Space-Shooter": "/action-games",
  "/games/Action/Platform-Game": "/action-games",
  "/games/Arcade/Asteroids": "/arcade-games",
  "/games/Arcade/Frogger": "/arcade-games",
  "/games/Arcade/Bubble-Shooter": "/arcade-games",
  "/games/Arcade/Candy-Crush": "/arcade-games",
  "/games/Arcade/Pac-Man": "/arcade-games",
  "/games/Arcade/Space-Invaders": "/arcade-games",
  "/games/Arcade/whack-a-bug": "/arcade-games",
  "/games/Casual/Living-RPS": "/casual-games",
  "/games/Casual/Dice-Roll-Simulator": "/casual-games",
  "/games/Casual/Speak-Number-Guessing": "/casual-games",
  "/games/Casual/Type-Number-Guessing": "/casual-games",
  "/games/Casual/Rhythm-Game": "/casual-games",
  "/games/Casual/Coloring-Book": "/casual-games",
  "/games/Casual/Whac-A-Mole-HTML": "/casual-games",
  "/games/Action/Crossy-Road": "/action-games",
  "/games/Arcade/Tower-Blocks": "/arcade-games",
  // 第三轮：内容被清洗成空壳的页面（noindex + 无正文），统一 301 回同类分类页
  "/games/Action/Clock-Out-Unseen": "/action-games",
  "/games/Action/Mario-Mix-2": "/action-games",
  "/games/Action/Pirate-Raid": "/action-games",
  "/games/Action/Pirate-Raiders": "/action-games",
  "/games/Action/Sandline": "/action-games",
  "/games/Action/Space-Shooter-3D": "/action-games",
  "/games/Action/Voidbound": "/action-games",
  "/games/Action/alien-battle": "/action-games",
  "/games/Action/anime-rift": "/action-games",
  "/games/Action/antigravity": "/action-games",
  "/games/Action/ascii-district": "/action-games",
  "/games/Action/astral-war": "/action-games",
  "/games/Action/billionaire-pit": "/action-games",
  "/games/Action/bird-shooter": "/action-games",
  "/games/Action/cannon-blaster": "/action-games",
  "/games/Action/canteen-crashers": "/action-games",
  "/games/Action/canyon-overdrive": "/action-games",
  "/games/Action/chrono-raid": "/action-games",
  "/games/Action/cinderfall": "/action-games",
  "/games/Action/cliffwalkers": "/action-games",
  "/games/Action/cool-platformer": "/action-games",
  "/games/Action/cosmic-cleaner": "/action-games",
  "/games/Action/dead-end": "/action-games",
  "/games/Action/deadblock-outbreak": "/action-games",
  "/games/Action/devil-king": "/action-games",
  "/games/Action/drone-io": "/action-games",
  "/games/Action/dropzone-royale": "/action-games",
  "/games/Action/fighter-fury": "/action-games",
  "/games/Action/fighter-jet": "/action-games",
  "/games/Action/flight-1073": "/action-games",
  "/games/Action/flip-jump": "/action-games",
  "/games/Action/flop-club": "/action-games",
  "/games/Action/foe-to-fleet": "/action-games",
  "/games/Action/gogh-strike": "/action-games",
  "/games/Action/gun-run": "/action-games",
  "/games/Action/gunman": "/action-games",
  "/games/Action/harbor-skirmish": "/action-games",
  "/games/Action/hollowmark": "/action-games",
  "/games/Action/iron-bastion": "/action-games",
  "/games/Action/level-devil": "/action-games",
  "/games/Action/mario": "/action-games",
  "/games/Action/miami-flap": "/action-games",
  "/games/Action/mog-mode": "/action-games",
  "/games/Action/moxride": "/action-games",
  "/games/Action/mr-nips": "/action-games",
  "/games/Action/nightborn-clash": "/action-games",
  "/games/Action/orbital-outpost": "/action-games",
  "/games/Action/parkour": "/action-games",
  "/games/Action/patch": "/action-games",
  "/games/Action/planet-visitor": "/action-games",
  "/games/Action/planet-war": "/action-games",
  "/games/Action/projectile-enemy": "/action-games",
  "/games/Action/robot-destruction": "/action-games",
  "/games/Action/runner-stage-1": "/action-games",
  "/games/Action/shadow-shooter": "/action-games",
  "/games/Action/shoot-enemy": "/action-games",
  "/games/Action/shooter": "/action-games",
  "/games/Action/sniper": "/action-games",
  "/games/Action/space-fighter": "/action-games",
  "/games/Action/stadium-elite": "/action-games",
  "/games/Action/stick-fighter": "/action-games",
  "/games/Action/survivor": "/action-games",
  "/games/Action/tee-shooter": "/action-games",
  "/games/Action/that-level-again-1": "/action-games",
  "/games/Action/that-level-again-2": "/action-games",
  "/games/Action/that-level-again-3": "/action-games",
  "/games/Action/that-level-again-4": "/action-games",
  "/games/Action/that-level-again-5": "/action-games",
  "/games/Action/the-crownless": "/action-games",
  "/games/Action/thornwake": "/action-games",
  "/games/Action/thunder-god": "/action-games",
  "/games/Action/tideglass-hunt": "/action-games",
  "/games/Action/tower-shooter": "/action-games",
  "/games/Action/trench-defence": "/action-games",
  "/games/Action/underground-boxing": "/action-games",
  "/games/Action/until-the-crown-falls": "/action-games",
  "/games/Action/urban-champion-3d": "/action-games",
  "/games/Action/vaccine-shooter": "/action-games",
  "/games/Action/vector-dive": "/action-games",
  "/games/Action/veilfall": "/action-games",
  "/games/Action/window-shooter": "/action-games",
  "/games/Action/zero-district-shells-3d": "/action-games",
  "/games/Arcade/Blobby-Volley": "/arcade-games",
  "/games/Arcade/Block-Drop": "/arcade-games",
  "/games/Arcade/Duck-Hunt": "/arcade-games",
  "/games/Arcade/Fresh-Oil": "/arcade-games",
  "/games/Arcade/Voidrunner": "/arcade-games",
  "/games/Arcade/abhita": "/arcade-games",
  "/games/Arcade/abyss-protocol": "/arcade-games",
  "/games/Arcade/apex-club": "/arcade-games",
  "/games/Arcade/bengaluru-orr-rush": "/arcade-games",
  "/games/Arcade/blue-bajaj-rally": "/arcade-games",
  "/games/Arcade/breakoid": "/arcade-games",
  "/games/Arcade/collector": "/arcade-games",
  "/games/Arcade/cosmic-tides": "/arcade-games",
  "/games/Arcade/demon": "/arcade-games",
  "/games/Arcade/desi-mayhem": "/arcade-games",
  "/games/Arcade/duck-off": "/arcade-games",
  "/games/Arcade/duskline-canyon-circuit": "/arcade-games",
  "/games/Arcade/endless-runner": "/arcade-games",
  "/games/Arcade/fang-starlight-run": "/arcade-games",
  "/games/Arcade/hot-wheeler": "/arcade-games",
  "/games/Arcade/itsy-bitsy-spider": "/arcade-games",
  "/games/Arcade/levi-skyrun": "/arcade-games",
  "/games/Arcade/neon-wake": "/arcade-games",
  "/games/Arcade/one-more-vine": "/arcade-games",
  "/games/Arcade/overdrive": "/arcade-games",
  "/games/Arcade/paperroute": "/arcade-games",
  "/games/Arcade/pelican-pedal": "/arcade-games",
  "/games/Arcade/pirates": "/arcade-games",
  "/games/Arcade/red-flag-game": "/arcade-games",
  "/games/Arcade/skicross": "/arcade-games",
  "/games/Arcade/spaceman": "/arcade-games",
  "/games/Arcade/storm-race": "/arcade-games",
  "/games/Arcade/sulli-run": "/arcade-games",
  "/games/Arcade/tidal-rush": "/arcade-games",
  "/games/Arcade/wildwake-rally": "/arcade-games",
  "/games/Arcade/zombie-escape-driver": "/arcade-games",
  "/games/Astra/Silent-Meridian": "/astra-games",
  "/games/Astra/Thunderfall": "/astra-games",
  "/games/Board/Late-Eastern-Han-Dynasty": "/board-games",
  "/games/Board/Three-Kingdoms": "/board-games",
  "/games/Casual/-toon-tank-arena": "/casual-games",
  "/games/Casual/Death-by-AI": "/casual-games",
  "/games/Casual/Dwellcraft": "/casual-games",
  "/games/Casual/Shopfloor": "/casual-games",
  "/games/Casual/Toy2Game": "/casual-games",
  "/games/Casual/above-the-rooftops": "/casual-games",
  "/games/Casual/agi-of-empires": "/casual-games",
  "/games/Casual/archer": "/casual-games",
  "/games/Casual/astra-arcade": "/casual-games",
  "/games/Casual/atlas-go": "/casual-games",
  "/games/Casual/basketball": "/casual-games",
  "/games/Casual/below-the-hollow": "/casual-games",
  "/games/Casual/bowling": "/casual-games",
  "/games/Casual/bubble-wrap-simulator": "/casual-games",
  "/games/Casual/buttermilk": "/casual-games",
  "/games/Casual/cabsolutely": "/casual-games",
  "/games/Casual/chao-party": "/casual-games",
  "/games/Casual/cooking": "/casual-games",
  "/games/Casual/cricket-123": "/casual-games",
  "/games/Casual/czech-adventures": "/casual-games",
  "/games/Casual/dash-dinner": "/casual-games",
  "/games/Casual/dave-the-diver": "/casual-games",
  "/games/Casual/dont-look-away": "/casual-games",
  "/games/Casual/dungeon-of-astra": "/casual-games",
  "/games/Casual/dust-front": "/casual-games",
  "/games/Casual/europe-the-game": "/casual-games",
  "/games/Casual/falling-catcher": "/casual-games",
  "/games/Casual/frontline-command": "/casual-games",
  "/games/Casual/fruit-basket": "/casual-games",
  "/games/Casual/fruit-cosmics": "/casual-games",
  "/games/Casual/ironwood": "/casual-games",
  "/games/Casual/junk-run": "/casual-games",
  "/games/Casual/land-if-you-can": "/casual-games",
  "/games/Casual/last-train-to-the-sea": "/casual-games",
  "/games/Casual/loulous-apartment": "/casual-games",
  "/games/Casual/lumbridge": "/casual-games",
  "/games/Casual/mini-moto": "/casual-games",
  "/games/Casual/minimum-rage": "/casual-games",
  "/games/Casual/monopoly-city": "/casual-games",
  "/games/Casual/must-make-paperclips": "/casual-games",
  "/games/Casual/no-moat": "/casual-games",
  "/games/Casual/outerstead": "/casual-games",
  "/games/Casual/penalty": "/casual-games",
  "/games/Casual/pocket-01": "/casual-games",
  "/games/Casual/realm-of-seratari": "/casual-games",
  "/games/Casual/spy-or-lie": "/casual-games",
  "/games/Casual/starship-foundry": "/casual-games",
  "/games/Casual/stillwater-aquarium": "/casual-games",
  "/games/Casual/sundrift": "/casual-games",
  "/games/Casual/sunlandia": "/casual-games",
  "/games/Casual/table-tennis": "/casual-games",
  "/games/Casual/the-legend-of-deller": "/casual-games",
  "/games/Casual/the-sunshard": "/casual-games",
  "/games/Casual/tower": "/casual-games",
  "/games/Casual/westward": "/casual-games",
  "/games/Casual/zork": "/casual-games",
  "/games/FPS/Nazi-Zombies-Portable": "/action-games",
  "/games/Puzzle/6oct": "/puzzle-games",
  "/games/Puzzle/Alibi": "/puzzle-games",
  "/games/Puzzle/Cialdini-3D": "/puzzle-games",
  "/games/Puzzle/Color-Guessing": "/puzzle-games",
  "/games/Puzzle/Five-Rungs": "/puzzle-games",
  "/games/Puzzle/Mind-Meter": "/puzzle-games",
  "/games/Puzzle/bonkshot": "/puzzle-games",
  "/games/Puzzle/cargo-stack": "/puzzle-games",
  "/games/Puzzle/circuit-bulb": "/puzzle-games",
  "/games/Puzzle/colour-pour": "/puzzle-games",
  "/games/Puzzle/connected": "/puzzle-games",
  "/games/Puzzle/cut-rope": "/puzzle-games",
  "/games/Puzzle/four-dots": "/puzzle-games",
  "/games/Puzzle/hot-cold-hunt": "/puzzle-games",
  "/games/Puzzle/infinite-garden": "/puzzle-games",
  "/games/Puzzle/lantern-cove": "/puzzle-games",
  "/games/Puzzle/laser-bounce": "/puzzle-games",
  "/games/Puzzle/link": "/puzzle-games",
  "/games/Puzzle/mystery-town": "/puzzle-games",
  "/games/Puzzle/pairing": "/puzzle-games",
  "/games/Puzzle/pathfinder": "/puzzle-games",
  "/games/Puzzle/perfect-square": "/puzzle-games",
  "/games/Puzzle/screw-master": "/puzzle-games",
  "/games/Puzzle/slide-puzzle": "/puzzle-games",
  "/games/Puzzle/square-one": "/puzzle-games",
  "/games/Puzzle/text-adventure": "/puzzle-games",
  "/games/Puzzle/tile-tap": "/puzzle-games",
  "/games/Puzzle/unruly": "/puzzle-games",
};

// 整页下线
const GONE_PAGES = {
  "/memory-games": "/casual-games",
  "/memory-games.html": "/casual-games",
  "/typing-games": "/casual-games",
  "/typing-games.html": "/casual-games",
  "/blog/how-to-play-2048-strategy": "/puzzle-games",
  "/blog/how-to-play-2048-strategy.html": "/puzzle-games",
  "/blog/how-to-play-minesweeper": "/puzzle-games",
  "/blog/how-to-play-minesweeper.html": "/puzzle-games",
  "/blog/sudoku-for-beginners": "/puzzle-games",
  "/blog/sudoku-for-beginners.html": "/puzzle-games",
  "/blog/chess-for-beginners": "/board-games",
  "/blog/chess-for-beginners.html": "/board-games",
  "/blog/best-board-games-online": "/board-games",
  "/blog/best-board-games-online.html": "/board-games",
  "/blog/how-to-type-faster": "/casual-games",
  "/blog/how-to-type-faster.html": "/casual-games",
  "/blog/best-typing-word-games": "/casual-games",
  "/blog/best-typing-word-games.html": "/casual-games",
  "/blog/best-arcade-classics-online": "/arcade-games",
  "/blog/best-arcade-classics-online.html": "/arcade-games",
  "/blog/best-browser-puzzle-games": "/puzzle-games",
  "/blog/best-browser-puzzle-games.html": "/puzzle-games",
};

function matchGone(path) {
  if (GONE_PAGES[path]) return GONE_PAGES[path];
  const clean = path.endsWith("/") ? path.slice(0, -1) : path;
  if (GONE[clean]) return GONE[clean];
  // /games/Baord/Slug/play/… 之类子路径：取前三段
  const m = clean.match(/^\/games\/([^/]+)\/([^/]+)/);
  if (m) {
    const key = `/games/${m[1]}/${m[2]}`;
    if (GONE[key]) return GONE[key];
  }
  return null;
}

export async function onRequest(context) {
  const { request, env } = context;
  const url = new URL(request.url);
  const host = url.hostname.toLowerCase();
  const path = url.pathname;

  // ---------- 门户域 suipce.com ----------
  if (host === PORTAL_HOST) {
    // 根路径与 /index.html 出门户页（200 重写，非跳转）
    // 注意必须用目录形式 /portal/：请求 /portal/index.html 会被 Pages 的 clean-URL
    // 规则 308 到 /portal/，形成「根 → portal → 根」的循环。
    if (path === "/" || path === "/index.html") {
      return env.ASSETS.fetch(new Request(new URL("/portal/", url), request));
    }
    // 门户自己的 robots
    if (path === "/robots.txt") {
      return env.ASSETS.fetch(new Request(new URL("/portal/robots.txt", url), request));
    }
    // 门户自己的 sitemap：主域只有 1 个页面，不能 301 到游戏域
    // （否则等于向 Google 宣称 suipce.com 有 644 个页面，全部落在别的域上）
    if (path === "/sitemap.xml") {
      return env.ASSETS.fetch(new Request(new URL("/portal/sitemap.xml", url), request));
    }
    // 门户副本不外露，收敛到根
    if (path === "/portal" || path === "/portal/" || path === "/portal/index.html") {
      return Response.redirect("https://suipce.com/", 301);
    }
    // 其余旧路径（旧游戏页、旧 blog）301 到游戏域，保留权重
    return Response.redirect(
      new URL(path + url.search, `https://${GAME_HOST}`).toString(),
      301
    );
  }

  // ---------- 游戏域与 pages.dev 预览域 ----------
  // 门户副本不外露（避免 game 域也暴露门户页，形成重复内容）
  if (path === "/portal" || path === "/portal/") {
    return Response.redirect("https://suipce.com/", 301);
  }
  // 已下线游戏与页面：永久 301 到同类分类页
  const dest = matchGone(path);
  if (dest) {
    return Response.redirect(`https://${GAME_HOST}${dest}`, 301);
  }
  return env.ASSETS.fetch(request);
}
