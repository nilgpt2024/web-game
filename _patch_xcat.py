# -*- coding: utf-8 -*-
"""在站内分类页（action/arcade/casual/puzzle/board）的游戏网格首位插入「AI 3D 大作」入口卡，
形成分类页 ↔ AI 3D 货架的交叉内链（对齐 Poki 在网格里插分类入口卡的做法）。幂等：已存在则跳过。
"""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
TARGETS = ["action-games.html", "arcade-games.html", "casual-games.html",
           "puzzle-games.html", "board-games.html"]

CARD = ('<a href="astra-3d-games" class="game-card xcat-card" '
        'style="border:1px dashed rgba(124,108,255,.5);background:rgba(124,108,255,.08)">'
        '<div class="game-icon" style="font-size:1.5rem">🚀</div>'
        '<div class="game-name">AI 3D Blockbusters</div>'
        '<div style="font-size:.8rem;color:var(--text-secondary);margin-top:.35rem;line-height:1.4">'
        '30 hand-tested 3D builds made with GPT Astra — mecha, racing, horror</div></a>')

ANCHOR = '<div class="games-grid">'


def patch(path):
    p = os.path.join(ROOT, path)
    if not os.path.exists(p):
        return "missing"
    src = open(p, encoding="utf-8").read()
    if 'astra-3d-games" class="game-card' in src:
        return "skip"
    if ANCHOR not in src:
        return "no-anchor"
    src = src.replace(ANCHOR, ANCHOR + CARD, 1)
    open(p, "w", encoding="utf-8").write(src)
    return "ok"


if __name__ == "__main__":
    for t in TARGETS:
        print(t, patch(t))
