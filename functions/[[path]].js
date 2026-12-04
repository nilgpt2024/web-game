// Cloudflare Pages catch-all —— 按主机名分发。
// 域名架构：game.suipce.com = 游戏正典，suipce.com = 门户（game + tools + codefilm 三站入口），tools.suipce.com 独立项目。
//
// 为什么用 Function 而不是 _redirects 的 host 规则：
// Pages 的 _redirects 只按 path 匹配，source 里写绝对 host（如 https://suipce.com/）不会生效，
// 因此门户域的根重写与旧路径 301 统一在这里处理。

const PORTAL_HOST = "suipce.com";
const GAME_HOST = "game.suipce.com";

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
  return env.ASSETS.fetch(request);
}
