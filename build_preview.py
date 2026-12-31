"""Inline every asset into one self-contained HTML file (for hosts that allow only a single file)."""
import base64, re, pathlib, sys
root = pathlib.Path(__file__).parent
html = (root / "previous.html").read_text(encoding="utf-8")
mime = {".jpg": "image/jpeg", ".svg": "image/svg+xml"}
def uri(p): return f"data:{mime[p.suffix]};base64," + base64.b64encode(p.read_bytes()).decode()
slides = [uri(root / f"assets/slides/{i:02d}.jpg") for i in range(1, 21)]
old = "const src = i => `assets/slides/${String(i+1).padStart(2,'0')}.jpg`;"
assert old in html
html = html.replace(old, "const SLIDE_DATA = " + repr(slides).replace("'", '"') + ";\nconst src = i => SLIDE_DATA[i];")
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else root / "portfolio-preview.html")
out.write_text(html, encoding="utf-8"); print(out, round(out.stat().st_size / 1e6, 2), "MB")
