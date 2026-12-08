"""Regenerate every figure in docs/images/.

Usage:  python docs/scripts/draw_figures.py
Needs:  matplotlib, pillow. Same house style as riffai-dev-skills. Fonts (Humor Sans, Space Mono) are downloaded to docs/scripts/fonts/ on first run.

House style
- Explainer figures: xkcd hand-drawn, Humor Sans, 4 colours only (ink, white, light yellow, red).
  Yellow = a human decision. Red = the one thing not to miss (failure path, stop).
- Hero banner: monochrome, thin lines, Space Mono.
"""
from __future__ import annotations

import urllib.request
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "images"
FONTS = Path(__file__).resolve().parent / "fonts"
FONT_URLS = {
    "Humor-Sans.ttf": "https://raw.githubusercontent.com/shreyankg/xkcd-desktop/master/Humor-Sans.ttf",
    "SpaceMono-Regular.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/spacemono/SpaceMono-Regular.ttf",
    "SpaceMono-Bold.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/spacemono/SpaceMono-Bold.ttf",
}
INK, RED, YELLOW, GREY = "#222222", "#d9381e", "#fff3cd", "#9a9a9a"


def ensure_fonts() -> None:
    FONTS.mkdir(parents=True, exist_ok=True)
    for name, url in FONT_URLS.items():
        path = FONTS / name
        if not path.exists():
            urllib.request.urlretrieve(url, path)
        fm.fontManager.addfont(str(path))


def save(fig, name: str, colors: int = 24) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    fig.savefig(path, dpi=110, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    Image.open(path).convert("RGB").quantize(colors=colors).save(path)
    print(f"wrote {path.relative_to(ROOT)}")


# ---------- xkcd helpers ----------
def xkcd_canvas(w: float, h: float):
    plt.xkcd(scale=1, length=100, randomness=2)
    plt.rcParams.update({"font.family": "Humor Sans", "font.size": 13, "path.effects": []})
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text, kind="normal", size=12):
    fc, lw = {"normal": ("white", 1.6), "gate": (YELLOW, 2.4)}[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc=fc, ec=INK, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size, color=INK)


def frame(ax, x, y, w, h, label=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.2",
                                fc="none", ec=INK, lw=1.1, ls="--"))
    if label:
        ax.text(x + 0.15, y + h - 0.32, label, fontsize=11, color=INK)


def arrow(ax, p, q, color=INK, label=None, label_dy=0.15, size=11):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=16, lw=1.6, color=color))
    if label:
        ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + label_dy, label, ha="center",
                fontsize=size, color=color)


def poly(ax, pts, color=INK, head=True):
    for a, b in zip(pts[:-2], pts[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=1.6)
    if head:
        arrow(ax, pts[-2], pts[-1], color=color)
    else:
        ax.plot([pts[-2][0], pts[-1][0]], [pts[-2][1], pts[-1][1]], color=color, lw=1.6)


def insight(ax, x, y, text):
    ax.text(x, y, text, ha="center", fontsize=14, color=INK)


# ---------- figures ----------
def hero() -> None:
    fig, ax = xkcd_canvas(13, 4.6)
    ax.text(0.35, 3.75, "toothless-studio", fontsize=46, color=INK)
    ax.text(0.4, 3.15, "idea to published cartoon Short, all in code: pitch, script, voice, 3D render, QA, upload, learn",
            fontsize=14, color=INK)
    frame(ax, 0.2, 0.25, 12.6, 2.45, None)
    ax.text(12.65, 2.4, "the agent runs this", ha="right", fontsize=11, color=INK)
    stages = [("IDEATE", "normal"), ("pick", "gate"), ("SCRIPT", "normal"), ("PRODUCE", "normal"),
              ("QA", "normal"), ("approve", "gate"), ("PUBLISH", "normal"), ("LEARN", "normal")]
    widths = {"normal": 1.38, "gate": 1.05}
    x = 0.4
    prev = None
    for name, kind in stages:
        w = widths[kind]
        box(ax, x, 0.8, w, 1.0, name, kind=kind, size=13 if kind == "normal" else 12)
        if prev is not None:
            arrow(ax, (prev, 1.3), (x, 1.3))
        prev = x + w
        x += w + 0.24
    ax.text(6.5, 0.4, "yellow = the owner decides.  everything else: the agent makes it, checks it, writes it down.",
            ha="center", fontsize=11, color=INK)
    save(fig, "hero.png")


def pipeline() -> None:
    fig, ax = xkcd_canvas(13, 6.0)
    insight(ax, 6.5, 5.55, "the agent runs the line; the owner picks plots and says yes before anything goes public")
    stages = [("IDEATE\n25 pitches,\nscored", 0.2, 1.6, "normal"), ("pick\nplots", 2.1, 1.1, "gate"),
              ("SCRIPT\nbeats to\n60-75 s", 3.5, 1.6, "normal"),
              ("PRODUCE\nvoice, scene,\nrender", 5.4, 1.7, "normal"),
              ("QA\nchecks +\ncontact sheet", 7.4, 1.7, "normal"),
              ("watch\n+ yes", 9.4, 1.1, "gate"), ("PUBLISH\nprivate,\nthen public", 10.8, 1.95, "normal")]
    for t, x, w, k in stages:
        box(ax, x, 3.0, w, 1.5, t, kind=k, size=11)
    for a, b in [(1.8, 2.1), (3.2, 3.5), (5.1, 5.4), (7.1, 7.4), (9.1, 9.4), (10.5, 10.8)]:
        arrow(ax, (a, 3.75), (b, 3.75))
    poly(ax, [(8.25, 3.0), (8.25, 2.45), (6.25, 2.45), (6.25, 3.0)], color=RED)
    ax.text(7.25, 2.05, "fail: fix and re-render (max 3)", ha="center", fontsize=11, color=RED)
    box(ax, 10.5, 0.45, 2.25, 1.1, "LEARN\nweekly stats", size=11)
    arrow(ax, (11.75, 3.0), (11.65, 1.55))
    poly(ax, [(10.5, 1.0), (1.0, 1.0), (1.0, 3.0)])
    ax.text(5.8, 0.6, "pillar weights and lessons shape the next batch of pitches", ha="center", fontsize=11)
    save(fig, "pipeline.png")


def anatomy() -> None:
    fig, ax = xkcd_canvas(13, 6.6)
    insight(ax, 6.5, 6.2, "one install, four kinds of parts: you type commands, hooks keep everyone honest")
    cols = [
        ("COMMANDS  (you type)", ["/toothless-studio:setup", "/toothless-studio:pitch", "/toothless-studio:episode",
                                  "/toothless-studio:publish", "/toothless-studio:learn"]),
        ("SKILLS  (the playbook)", ["toothless", "toothless-ideate", "toothless-script", "toothless-produce",
                                    "toothless-qa", "toothless-publish", "toothless-learn"]),
        ("AGENTS  (fresh eyes)", ["story-critic", "frame-qa"]),
    ]
    for i, (title, items) in enumerate(cols):
        x = 0.3 + i * 3.3
        frame(ax, x, 0.35, 3.0, 5.3, None)
        ax.text(x + 1.5, 5.25, title, ha="center", fontsize=11.5)
        for j, item in enumerate(items):
            ax.text(x + 1.5, 4.6 - j * 0.6, item, ha="center", fontsize=10.5 if i == 0 else 11)
    for i in range(2):
        arrow(ax, (3.3 + i * 3.3, 3.0), (3.6 + i * 3.3, 3.0))
    box(ax, 10.3, 3.3, 2.5, 2.3, "SessionStart\nhook\n\nepisode board\nfrom registry", size=11)
    box(ax, 10.3, 0.35, 2.5, 2.6, "PreToolUse\nguard\n\n.env, keys on the\ncommand line,\nrenders in git\n= blocked", size=10.5)
    ax.add_patch(FancyBboxPatch((10.3, 0.35), 2.5, 2.6, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc="none", ec=RED, lw=2.0))
    save(fig, "anatomy.png")


def qa_loop() -> None:
    fig, ax = xkcd_canvas(13, 5.6)
    insight(ax, 6.5, 5.2, "the agent looks at every shot before the owner spends a minute on it")
    box(ax, 0.3, 2.6, 2.1, 1.4, "render\nout/*.mp4", size=11)
    frame(ax, 2.9, 1.9, 7.0, 2.85, "evidence from this session, not \"should be fine\"")
    box(ax, 3.2, 2.6, 2.9, 1.4, "qa_check.py\nspec, loudness,\nblack frames, captions", size=10.5)
    box(ax, 6.7, 2.6, 2.9, 1.4, "contact sheet\none tile per line\n(+ frame-qa agent)", size=10.5)
    box(ax, 10.5, 2.6, 2.2, 1.4, "send mp4\nto owner", kind="gate", size=11)
    arrow(ax, (2.4, 3.3), (3.2, 3.3))
    arrow(ax, (6.1, 3.3), (6.7, 3.3), label="pass")
    arrow(ax, (9.6, 3.3), (10.5, 3.3))
    poly(ax, [(4.65, 2.6), (4.65, 1.3), (1.35, 1.3), (1.35, 2.6)], color=RED)
    poly(ax, [(8.15, 2.6), (8.15, 0.7), (0.9, 0.7), (0.9, 2.6)], color=RED)
    ax.text(3.0, 1.0, "FAIL", fontsize=11, color=RED)
    ax.text(5.3, 0.35, "camera in a mesh, speaker off frame, dark faces: fix scene, re-render", fontsize=11, color=RED)
    save(fig, "qa-loop.png")


def publish_gate() -> None:
    fig, ax = xkcd_canvas(13, 5.0)
    insight(ax, 6.5, 4.6, "private first; public only on the owner's yes to that exact list")
    box(ax, 0.3, 2.2, 2.4, 1.4, "metadata\nhook title, #shorts,\nmade for kids", size=10.5)
    frame(ax, 3.2, 1.6, 4.3, 2.55, "owner's Chrome, personal account")
    box(ax, 3.45, 2.2, 1.2, 1.4, "YouTube\nprivate", size=10.5)
    box(ax, 4.75, 2.2, 1.2, 1.4, "TikTok\nonly me", size=10.5)
    box(ax, 6.05, 2.2, 1.2, 1.4, "Facebook\ndraft", size=10.5)
    box(ax, 8.1, 2.2, 2.0, 1.4, "one message:\nlinks, titles,\nschedule", size=10.5)
    box(ax, 10.7, 2.2, 2.0, 1.4, "owner\nsays yes", kind="gate", size=12)
    arrow(ax, (2.7, 2.9), (3.45, 2.9))
    arrow(ax, (7.5, 2.9), (8.1, 2.9))
    arrow(ax, (10.1, 2.9), (10.7, 2.9))
    arrow(ax, (11.7, 2.2), (11.7, 1.25))
    ax.text(11.7, 0.95, "public / scheduled 18:30", ha="center", fontsize=11)
    ax.text(0.4, 0.55, "\"upload it\" starts the gate; it is not the yes", fontsize=12, color=RED)
    save(fig, "publish-gate.png")


if __name__ == "__main__":
    ensure_fonts()
    for fn in (hero, pipeline, anatomy, qa_loop, publish_gate):
        fn()
