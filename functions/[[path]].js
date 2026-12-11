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
