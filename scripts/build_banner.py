"""Build the self-contained profile card. Edit the fields below, then rerun."""

from pathlib import Path
from xml.sax.saxutils import escape

HANDLE = "syhmighfr"
PROFILE = {
    "role": "Aspiring DevOps Engineer",
    "code": "Python, TypeScript, Bash",
    "web": "React, Tailwind CSS, MySQL",
    "tools": "Linux, Docker, GitHub Actions",
    "ai/ml": "TensorFlow Lite (on-device)",
}
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile-banner.svg"


def text(x, y, value, color="#e6edf3", size=15):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}">'
            f'{escape(value)}</text>')


def cat():
    rows = [
        r"     /\_____/\ ",
        r"    /         \ ",
        r"   =  o  ^  o  =",
        r"    \    w    /",
        r"    /'-------'\   _",
        r"   /   |   |   \ / )",
        r"  (    |   |    V /",
        r"   '---'---'-----'",
    ]
    for i, row in enumerate(rows):
        y = 64 + i * 17
        if i != 2:
            yield text(24, y, row, "#a5d6ff", 17)
            continue

        # Only the eyes change. Leave them open in static SVG viewers.
        for eyes, opacity, values in [
            ("o", 1, "1;0;1;0;1;0;1;1"),
            ("-", 0, "0;1;0;1;0;1;0;0"),
        ]:
            yield f'<g opacity="{opacity}">'
            yield ('<animate attributeName="opacity" calcMode="discrete" '
                   f'values="{values}" keyTimes="0;.35;.37;.82;.84;.87;.89;1" '
                   'dur="7s" repeatCount="indefinite"/>')
            yield text(24, y, row.replace("o", eyes), "#7ee787", 17)
            yield "</g>"


def build():
    svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="205" viewBox="0 0 760 205" xml:space="preserve" font-family="ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace">
<title>Terminal profile and blinking ASCII cat</title>
<rect x=".5" y=".5" width="759" height="204" rx="12" fill="#0d1117" stroke="#30363d"/>
<path d="M1 36H759 M264 52V189" stroke="#30363d"/>
<circle cx="20" cy="18" r="5" fill="#ff5f57"/>
<circle cx="37" cy="18" r="5" fill="#febc2e"/>
<circle cx="54" cy="18" r="5" fill="#28c840"/>''',
           text(80, 23, "intro.sh — live", "#b1bac4", 13)]

    svg.extend(cat())
    svg.append(text(290, 68, f"$ whoami  →  {HANDLE}", "#7ee787", 17))
    for i, (label, value) in enumerate(PROFILE.items()):
        y = 92 + i * 22
        svg.append(text(290, y, label, "#a5d6ff"))
        svg.append(text(354, y, ": " + value))
    return "\n".join(svg + ["</svg>", ""])


if __name__ == "__main__":
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(build().encode("utf-8"))
