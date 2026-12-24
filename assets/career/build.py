"""Draws the career trace in the profile README. Edit JOBS, then run: python3 assets/career/build.py"""
from datetime import date
from pathlib import Path

# company, first month, last month (None = current), wide label, narrow label
JOBS = [
    ("Yahoo", (2026, 8), None, "Calendar backend: CalDAV and RSVP", "Calendar backend"),
    ("Oracle", (2024, 5), (2026, 4), "Notification platform", "Notification platform"),
    ("PayPal", (2021, 6), (2024, 5), "Data lineage and a SQL parser", "Data lineage, SQL parser"),
    ("Otis", (2018, 7), (2021, 5), "Live video and IoT pipelines", "Live video, IoT pipelines"),
]
THEMES = {
    "light": dict(text="#1f2328", muted="#59636e", axis="#d1d9e0", past="#dfe5eb", now="#1a7f37"),
    "dark": dict(text="#f0f6fc", muted="#9198a1", axis="#3d444d", past="#323b47", now="#3fb950"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
today = date.today()
NOW = today.year + (today.month - 1 + today.day / 31) / 12
T0 = 2018.5


def span(start, end):
    return start[0] + (start[1] - 1) / 12, NOW if end is None else end[0] + end[1] / 12


def draw(theme, narrow):
    c = THEMES[theme]
    w, left, right = (360, 1, 1) if narrow else (846, 72, 1)
    row, bar, size = (46, 10, 14) if narrow else (38, 28, 14)
    x = lambda t: left + (t - T0) / (NOW - T0) * (w - left - right)
    bottom = len(JOBS) * row + 4
    h = bottom + 40  # includes space before the next heading
    text = lambda px, y, s, fill, extra="": f'<text x="{px:.1f}" y="{y}" fill="{fill}" {extra}>{s}</text>'
    out = []
    for year in range(2019, today.year + 1, 2 if narrow else 1):
        out.append(f'<path d="M{x(year):.1f} {bottom}v5" stroke="{c["muted"]}"/>')
        out.append(text(x(year), bottom + 19, year, c["muted"], 'font-size="12" text-anchor="middle"'))
    out.append(f'<path d="M{left} {bottom}H{w - right}" stroke="{c["axis"]}"/>')
    out.append(text(w - right, bottom + 19, "now", c["now"], 'font-size="12" font-weight="600" text-anchor="end"'))
    for i, (name, start, end, wide_label, narrow_label) in enumerate(JOBS):
        a, b = map(x, span(start, end))
        y, fill = i * row, c["now"] if end is None else c["past"]
        by = y + 24 if narrow else y + (row - bar) // 2
        out.append(f'<rect x="{a:.1f}" y="{by}" width="{b - a:.1f}" height="{bar}" rx="3" fill="{fill}"/>')
        if narrow:
            out.append(f'<text x="0" y="{y + 17}" fill="{c["text"]}"><tspan font-weight="600">{name}</tspan>'
                       f'<tspan dx="8" fill="{c["muted"]}">{narrow_label}</tspan></text>')
        else:
            ty = by + 19
            out.append(text(0, ty, name, c["text"], 'font-weight="600"'))
            where = (a - 10, 'text-anchor="end"') if end is None else (a + 10, "")
            out.append(text(where[0], ty, wide_label, c["text"], where[1]))
    body = "\n".join(out)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{FONT}" font-size="{size}">\n{body}\n</svg>\n')


for theme in THEMES:
    for narrow in (False, True):
        name = f"{theme}{'-narrow' if narrow else ''}.svg"
        Path(__file__).with_name(name).write_text(draw(theme, narrow))
