"""Build the self-contained profile card. Edit the fields below, then rerun."""

from pathlib import Path
from xml.sax.saxutils import escape

HANDLE = "<handle>"
PROFILE = {
    "role": "<role>",
    "stack": "<stack>",
    "infra": "<infra>",
    "ai/ml": "<ai_ml>",
}
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile-banner.svg"


def text(x, y, value, color="#e6edf3", size=15):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}">'
            f'{escape(value)}</text>')


def rack(step):
    edge = "+--------------------+"
    rows = [edge]
    for unit in range(3):
        lights = "".join("#" if (i - step - unit * 2) % 8 < 3 else "."
                         for i in range(8))
        rows.extend([f"| <>  {lights}  [::] |", edge])
    rows.append("    < TX & RX >   " + "|/-\\"[step % 4])
    return rows


def build():
    svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="205" viewBox="0 0 760 205" xml:space="preserve" font-family="ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace">
<title>Terminal profile and animated ASCII server rack</title>
<rect x=".5" y=".5" width="759" height="204" rx="12" fill="#0d1117" stroke="#30363d"/>
<path d="M1 36H759 M264 52V189" stroke="#30363d"/>
<circle cx="20" cy="18" r="5" fill="#ff5f57"/>
<circle cx="37" cy="18" r="5" fill="#febc2e"/>
<circle cx="54" cy="18" r="5" fill="#28c840"/>''',
           text(80, 23, "intro.sh — live", "#b1bac4", 13)]

    # Repeat the initial state at the loop boundary; show frame zero without SMIL.
    for step in range(8):
        values = ";".join(str(int(i % 8 == step)) for i in range(9))
        svg.append(f'<g opacity="{int(step == 0)}">')
        svg.append('<animate attributeName="opacity" calcMode="discrete" '
                   f'values="{values}" keyTimes="0;.125;.25;.375;.5;.625;.75;.875;1" '
                   'dur="1.6s" repeatCount="indefinite"/>')
        for i, row in enumerate(rack(step)):
            svg.append(text(33, 64 + i * 17, row, "#56d4dd" if i % 2 else "#58a6ff"))
        svg.append("</g>")

    svg.append(text(290, 68, f"$ whoami  →  {HANDLE}", "#7ee787", 17))
    for i, (label, value) in enumerate(PROFILE.items()):
        y = 98 + i * 26
        svg.append(text(290, y, label, "#a5d6ff"))
        svg.append(text(354, y, ": " + value))
    return "\n".join(svg + ["</svg>", ""])


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(build().encode("utf-8"))
