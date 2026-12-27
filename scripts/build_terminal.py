#!/usr/bin/env python3
"""Build the animated terminal shown in README.md.

    python3 scripts/build_terminal.py

Writes assets/terminal-{wide,narrow}-{dark,light}[-static].svg. No
dependencies. README.md picks a file by screen width, colour scheme and motion
preference.
Edit WIDE and NARROW below to change what the session says.

The resting state of every element is the finished session, and animation only
hides things before their time. The static files are the same drawing with
animation switched off, so they show the complete final frame.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
FS, CW, LH = 12, 7.2, 19  # font size, column width, row height (set per layout)
PAD, BAR = 20, 38         # side padding, title bar height

THEMES = {
    "dark": dict(bg="#16181d", bar="#22252c", line="#3a3f4a", fg="#e4e6eb", dim="#969daa",
                 acc="#f0a35e", ok="#6fcf8e", link="#7db7ff", snow="#e4e6eb", rock="#6b7385"),
    "light": dict(bg="#fdfcfa", bar="#edebe6", line="#cfcbc2", fg="#24262b", dim="#646a75",
                  acc="#ad5310", ok="#1d7a3e", link="#0b5cad", snow="#aab3c2", rock="#59616f"),
}

# Session steps:
#   ("type", text)            type a prompt into the input box and submit it
#   ("think", verb, seconds)  show the spinner
#   ("row", seconds, *spans)  print a row, then wait; a span is (column, text, style)
#   ("hero",)                 the welcome panel
def row(wait, *spans):
    return ("row", wait, *spans)

GAP = row(.05)

WIDE = dict(
    font=12, line=19, cols=116, rows=33, title="akash — lead-ai-engineer — 116×33",
    placeholder='Try "what should we build next?"',
    status=("? for shortcuts", "~/akashtalole  main"),
    hero=dict(rows=7, split=42, text=[
        (1, 19, "Akash Talole", "b"), (2, 19, "Lead AI Engineer", "acc"),
        (4, 19, "Multi-agent systems", "dim"), (5, 19, "Agent security", "dim"),
        (1, 45, "Focus", "acc"),
        (2, 45, "Agentic AI and coding agents", "fg"),
        (3, 45, "Securing agents against the OWASP agentic Top 10", "fg"),
        (4, 45, "Observability: latency, quality and cost", "fg"),
        (5, 45, "Open to open source collaboration", "dim")]),
    steps=[
        ("hero",), GAP,
        ("type", "what has akash shipped?"),
        ("think", "Exploring", 1.4),
        row(.5, (0, "●", "ok"), (2, "I'll read the public repos instead of trusting the bio.", "fg")), GAP,
        row(.4, (0, "●", "ok"), (2, "Running 3 agents", "b")),
        row(.3, (3, "├─", "dim"), (6, "Explore", "b"), (15, "agent security", "fg"), (42, "3 workshops, 1 explorer", "dim")),
        row(.3, (3, "├─", "dim"), (6, "Explore", "b"), (15, "observability", "fg"), (42, "1 handbook, 3 demo apps", "dim")),
        row(.3, (3, "└─", "dim"), (6, "Explore", "b"), (15, "solution architecture", "fg"), (42, "1 stack selector", "dim")),
        ("think", "Synthesizing", 1.6), GAP,
        row(.3, (0, "●", "ok"), (2, "Akash builds AI agents, breaks them on purpose, and publishes the fixes.", "b")), GAP,
        row(.22, (2, "The-Claude-Expedition", "link"), (33, "Attack and defend agents built with Claude", "fg")),
        row(.22, (2, "The-Agentic-Expedition", "link"), (33, "Break-then-fix labs for all 10 OWASP agentic risks", "fg")),
        row(.22, (2, "The-Copilot-Studio-Expedition", "link"), (33, "The same climb with Microsoft-native controls", "fg")),
        row(.22, (2, "AI-OWASP", "link"), (33, "Interactive explorer and threat-model builder", "fg")),
        row(.22, (2, "AI-Observability", "link"), (33, "Enterprise handbook with a runnable OpenTelemetry stack", "fg")),
        row(.22, (2, "CloudAI-Stack-Selector", "link"), (33, "133 AI use cases mapped to Azure, AWS and Google Cloud", "fg")),
        GAP,
        ("type", "/stack"),
        ("think", "Loading", .7),
        row(.25, (2, "agents", "acc"), (14, "Claude Code · Claude Agent SDK · MCP · multi-agent systems", "fg")),
        row(.25, (2, "microsoft", "acc"), (14, "Copilot Studio · GitHub Copilot · Azure", "fg")),
        row(.25, (2, "security", "acc"), (14, "OWASP agentic Top 10 · threat modelling · red teaming", "fg")),
        row(.25, (2, "ops", "acc"), (14, "OpenTelemetry · Prometheus · Grafana · evals", "fg")),
        row(.25, (2, "code", "acc"), (14, "Python · JavaScript · Bicep", "fg")),
    ])

NARROW = dict(
    font=13, line=20, cols=44, rows=35, title="akash — lead-ai-engineer",
    placeholder='Try "what do we build next?"',
    status=("? for shortcuts", "main"),
    hero=dict(rows=6, split=None, text=[
        (1, 19, "Akash Talole", "b"), (2, 19, "Lead AI Engineer", "acc"),
        (3, 19, "Multi-agent systems", "dim"), (4, 19, "Agent security", "dim")]),
    steps=[
        ("hero",), GAP,
        ("type", "what has akash shipped?"),
        ("think", "Exploring", 1.4),
        row(.4, (0, "●", "ok"), (2, "Running 3 agents", "b")),
        row(.3, (2, "├─", "dim"), (5, "agent security", "fg")),
        row(.3, (2, "├─", "dim"), (5, "observability", "fg")),
        row(.3, (2, "└─", "dim"), (5, "solution architecture", "fg")),
        ("think", "Synthesizing", 1.6), GAP,
        row(.05, (0, "●", "ok"), (2, "Akash builds AI agents, breaks them", "b")),
        row(.3, (2, "on purpose, and publishes the fixes.", "b")), GAP,
        row(.05, (2, "The-Claude-Expedition", "link")),
        row(.25, (2, "Attack and defend Claude agents", "fg")),
        row(.05, (2, "The-Agentic-Expedition", "link")),
        row(.25, (2, "Labs for all 10 OWASP agentic risks", "fg")),
        row(.05, (2, "AI-OWASP", "link")),
        row(.25, (2, "Explorer and threat-model builder", "fg")),
        row(.05, (2, "AI-Observability", "link")),
        row(.25, (2, "Handbook with a runnable stack", "fg")),
        row(.05, (2, "CloudAI-Stack-Selector", "link")),
        row(.25, (2, "133 AI use cases across three clouds", "fg")),
        GAP,
        ("type", "/stack"),
        ("think", "Loading", .7),
        row(.2, (2, "agents", "acc"), (12, "Claude Code · Agent SDK · MCP", "fg")),
        row(.2, (2, "microsoft", "acc"), (12, "Copilot Studio · Azure", "fg")),
        row(.2, (2, "security", "acc"), (12, "OWASP agentic Top 10", "fg")),
        row(.2, (2, "ops", "acc"), (12, "OpenTelemetry · Grafana", "fg")),
        row(.2, (2, "code", "acc"), (12, "Python · JavaScript · Bicep", "fg")),
    ])

# Pixel mountain: S = snow, R = rock, F = summit flag
MOUNTAIN = ["......FF......", "......F.......", ".....SS.......", "....SSSS......",
            "...RSSRSR.SS..", "..RRRRRRRRSRR.", ".RRRRRRRRRRRRR"]


def text(x, y, s, cls):
    # textLength pins every span to the grid, whatever monospace font is installed.
    return (f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" textLength="{len(s) * CW:.1f}" '
            f'lengthAdjust="spacingAndGlyphs">{escape(s)}</text>')


def base(r):
    return r * LH + LH * .7


def hero(h, cols):
    height = h["rows"] * LH
    out = [f'<rect x="0" y="4" width="{cols * CW:.1f}" height="{height - 8}" rx="8" class="box" style="stroke:var(--acc)"/>']
    px, colour = 7, {"S": "snow", "R": "rock", "F": "acc"}
    top = (height - len(MOUNTAIN) * px * 1.5) / 2
    for j, line in enumerate(MOUNTAIN):
        for i, c in enumerate(line):
            if c in colour:
                out.append(f'<rect x="{18 + i * px}" y="{top + j * px * 1.5:.1f}" width="{px}" height="{px * 1.5}" class="{colour[c]}"/>')
    if h["split"]:
        x = h["split"] * CW
        out.append(f'<path d="M{x:.1f} 18V{height - 18}" class="box"/>')
    out += [text(c * CW, base(r), s, k) for r, c, s, k in h["text"]]
    return "".join(out)


def build(spec, theme, static=False):
    global FS, CW, LH
    FS, LH = spec["font"], spec["line"]
    CW = FS * .6
    cols, vis = spec["cols"], spec["rows"]
    inner = cols * CW
    W = inner + 2 * PAD
    top = BAR + 12
    spin_y = top + vis * LH
    box_y = spin_y + LH + 6
    box_h = 34
    H = box_y + box_h + 36
    body, prompts, spinners, scroll = [], [], [], []
    t, r = .6, 0

    def emit(content, height=1):
        nonlocal r
        if content:
            body.append(f'<g class="r" style="animation-delay:{t:.2f}s"><g transform="translate(0 {r * LH})">{content}</g></g>')
        r += height
        scroll.append((t, max(0, r - vis)))

    for step in spec["steps"]:
        kind = step[0]
        if kind == "hero":
            emit(hero(spec["hero"], cols), spec["hero"]["rows"])
            t += .9
        elif kind == "row":
            emit("".join(text(c * CW, base(0), s, k) for c, s, k in step[2:]))
            t += step[1]
        elif kind == "think":
            label = step[1] + "…"
            glyphs = "".join(f'<text x="0" y="{base(0)}" class="acc g" style="animation-delay:{-.15 * i:.2f}s">{g}</text>'
                             for i, g in enumerate("✻✳✢·"))
            spinners.append(f'<g class="w" style="animation-duration:{step[2]}s;animation-delay:{t:.2f}s">'
                            f'{glyphs}{text(2 * CW, base(0), label, "acc")}</g>')
            t += step[2]
        elif kind == "type":
            s = step[1]
            typing, n = len(s) * .055, len(s)
            hold = typing + .45
            # A background-coloured cover slides right one column at a time.
            prompts.append(
                f'<g class="w" style="animation-duration:{hold:.2f}s;animation-delay:{t:.2f}s">'
                f'<rect x="{3 * CW - 3:.1f}" y="4" width="{inner - 4 * CW:.1f}" height="{box_h - 8}" class="bg"/>'
                f'{text(3 * CW, 22, s, "fg")}'
                f'<g style="transform:translateX({n * CW:.1f}px);animation:type{len(prompts)} {typing:.2f}s steps({n}) {t:.2f}s backwards">'
                f'<rect x="{3 * CW:.1f}" y="4" width="{inner}" height="{box_h - 8}" class="bg"/>'
                f'<rect x="{3 * CW:.1f}" y="9" width="{CW}" height="17" class="cur"/></g></g>')
            t += hold
            emit(f'<rect x="-6" y="1" width="{inner + 12:.1f}" height="{LH - 2}" rx="4" class="barfill"/>'
                 + text(0, base(0), ">", "dim") + text(2 * CW, base(0), s, "fg"))
            emit("")
            t += .1

    total = t + .1
    frames, last = ["0%{transform:translateY(0)}"], 0
    for at, off in scroll:
        if off != last:
            frames.append(f"{at / total * 100:.2f}%{{transform:translateY(-{off * LH}px)}}")
            last = off
    end = last * LH
    frames.append(f"100%{{transform:translateY(-{end}px)}}")
    var = ";".join(f"--{k}:{v}" for k, v in THEMES[theme].items())
    left, right = spec["status"]
    css = f"""
svg{{{var}}}
text{{font:{FS}px ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"DejaVu Sans Mono","Liberation Mono",monospace;white-space:pre}}
.fg,.b{{fill:var(--fg)}}.b{{font-weight:700}}.dim{{fill:var(--dim)}}.acc{{fill:var(--acc)}}.ok{{fill:var(--ok)}}.link{{fill:var(--link)}}
.snow{{fill:var(--snow)}}.rock{{fill:var(--rock)}}.bg{{fill:var(--bg)}}.barfill{{fill:var(--bar)}}.cur{{fill:var(--fg)}}
.box{{fill:none;stroke:var(--line)}}
.r{{animation:in .12s backwards}}
.w{{opacity:0;animation:show 1s linear}}
.g{{opacity:0;animation:spin .6s step-end infinite}}
.blink{{animation:blink 1.1s step-end infinite}}
.scroll{{transform:translateY(-{end}px);animation:scroll {total:.2f}s step-end backwards}}
@keyframes in{{from{{opacity:0}}}}
@keyframes show{{from,to{{opacity:1}}}}
@keyframes spin{{0%{{opacity:1}}25%{{opacity:0}}}}
@keyframes blink{{50%{{opacity:0}}}}
@keyframes scroll{{{"".join(frames)}}}
{"".join(f"@keyframes type{i}{{from{{transform:translateX(0)}}}}" for i in range(len(prompts)))}
{"*{animation:none!important}" if static else ""}"""
    dots = "".join(f'<circle cx="{20 + 20 * i}" cy="{BAR / 2}" r="6" fill="{c}"/>'
                   for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" role="img" aria-label="Terminal session introducing Akash Talole, Lead AI Engineer">
<style>{css}</style>
<defs><clipPath id="win"><rect x=".5" y=".5" width="{W - 1:.0f}" height="{H - 1:.0f}" rx="11"/></clipPath>
<clipPath id="view"><rect x="0" y="{top}" width="{W:.0f}" height="{vis * LH}"/></clipPath>
<clipPath id="input"><rect x="1" y="1" width="{inner - 2:.1f}" height="{box_h - 2}" rx="7"/></clipPath></defs>
<g clip-path="url(#win)"><rect width="100%" height="100%" class="bg"/><rect width="100%" height="{BAR}" class="barfill"/>{dots}
<text x="{W / 2:.0f}" y="{BAR / 2 + 5}" class="dim" text-anchor="middle">{escape(spec["title"])}</text></g>
<g clip-path="url(#view)"><g transform="translate({PAD} {top})"><g class="scroll">{"".join(body)}</g></g></g>
<g transform="translate({PAD} {spin_y})">{"".join(spinners)}</g>
<g transform="translate({PAD} {box_y})"><g clip-path="url(#input)">{text(CW, 22, ">", "fg")}{text(3 * CW, 22, spec["placeholder"], "dim")}
<rect x="{3 * CW - 2:.1f}" y="9" width="2" height="17" class="cur blink"/>{"".join(prompts)}</g>
<rect x=".5" y=".5" width="{inner - 1:.1f}" height="{box_h - 1}" rx="7" class="box"/>
{text(CW, box_h + 21, left, "dim")}{text(inner - (len(right) + 1) * CW, box_h + 21, right, "dim")}</g>
<rect x=".5" y=".5" width="{W - 1:.0f}" height="{H - 1:.0f}" rx="11" class="box"/>
</svg>
"""


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for size, spec in (("wide", WIDE), ("narrow", NARROW)):
        for step in spec["steps"]:
            for c, s, _ in step[2:] if step[0] == "row" else ():
                assert c + len(s) <= spec["cols"], f"too wide for {size}: {s}"
        for theme in THEMES:
            for static, suffix in ((False, ""), (True, "-static")):
                (OUT / f"terminal-{size}-{theme}{suffix}.svg").write_text(build(spec, theme, static), encoding="utf-8")
