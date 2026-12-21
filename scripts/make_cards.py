#!/usr/bin/env python3
"""Generate the static SVG cards used by README.md. Run from the repo root."""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path("assets")
BG, BORDER = "#0d1117", "#30363d"
TITLE, TEXT, MUTED, ACCENT = "#e6edf3", "#9da7b3", "#7d8590", "#79c0ff"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

PROJECTS = [
    dict(file="context-compaction", title="Context Compaction", result="Research · benchmark",
         desc=["Benchmark of policies that shorten a coding",
               "agent's context while keeping what it needs",
               "to continue, scored with a rubric judge."],
         tags="Python · LLM evaluation"),
    dict(file="flowcore", title="FlowCore", result="Winner · Siemens Energy · HackUPC 2025",
         desc=["AI planning tool for modular data centers.",
               "Backend and LLM-driven configuration",
               "recommendations."],
         tags="Python · TypeScript · Gemma"),
    dict(file="bru", title="B.R.U", result="HackUPC 2026",
         desc=["Edge AI system for city-scale environmental",
               "monitoring. Backend, MQTT broker and Docker",
               "deployment."],
         tags="FastAPI · MQTT · Docker · ESP32"),
    dict(file="things", title="Things", result="2nd place · HackUDC 2026",
         desc=["LLM app that structures unorganized notes,",
               "with local model support and a Hugging Face",
               "integration."],
         tags="Python · LLMs · Hugging Face"),
]


def frame(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img">'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{BG}" stroke="{BORDER}"/>'
            f'{body}</svg>\n')


def t(x, y, s, size, fill, family=SANS, weight="400", anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')


def project(p):
    b = [t(24, 40, p["title"], 17, TITLE, weight="600"),
         t(24, 62, p["result"], 12, ACCENT)]
    for i, line in enumerate(p["desc"]):
        b.append(t(24, 92 + i * 19, line, 12.5, TEXT))
    b.append(t(24, 164, p["tags"], 11.5, MUTED, family=MONO))
    return frame(400, 186, "".join(b))


def paper():
    b = [t(28, 38, "PUBLICATION · CCIA 2026", 11, ACCENT, family=MONO),
         t(28, 66, "TrashUQ", 20, TITLE, weight="600"),
         t(28, 90, "Federated learning for intelligent waste monitoring", 13, TEXT),
         t(28, 108, "on Arduino UNO Q. Devices train locally and share", 13, TEXT),
         t(28, 126, "only model updates, aggregated with FedAvg.", 13, TEXT),
         t(28, 160, "IOS Press · FAIA vol. 431 · MQTT · gRPC", 11.5, MUTED, family=MONO)]
    stats = [("93.75%", "accuracy"), ("-44%", "communication,"), ("20", "clients")]
    sub = ["", "4-bit vs FP32", "simulated"]
    for i, (big, small) in enumerate(stats):
        x = 470 + i * 112
        b.append(t(x, 84, big, 26, TITLE, weight="600"))
        b.append(t(x, 106, small, 12, TEXT))
        if sub[i]:
            b.append(t(x, 122, sub[i], 12, TEXT))
    b.append(t(470, 160, "Simulation results, mean of 3 seeds", 11.5, MUTED, family=MONO))
    b.append(f'<line x1="440" y1="34" x2="440" y2="164" stroke="{BORDER}"/>')
    return frame(808, 186, "".join(b))


def main():
    OUT.mkdir(exist_ok=True)
    for p in PROJECTS:
        (OUT / f"card-{p['file']}.svg").write_text(project(p), encoding="utf-8")
    (OUT / "card-trashuq.svg").write_text(paper(), encoding="utf-8")


if __name__ == "__main__":
    main()
