"""Siapkan folder dist/pages untuk GitHub Pages."""

from pathlib import Path
from shutil import copy2, copytree

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "dist" / "pages"
STATIC = SITE / "static"
PYTHON = STATIC / "python"

PYTHON.mkdir(parents=True, exist_ok=True)
copytree(ROOT / "static", STATIC, dirs_exist_ok=True)
copy2(ROOT / "pages" / "crypto-worker.js", STATIC)
copy2(ROOT / "pages" / "browser_api.py", PYTHON)
for filename in ("crypto_operations.py", "modified_blowfish.py", "random_lsb.py", "metrics.py"):
    copy2(ROOT / filename, PYTHON)

templates = Environment(
    loader=FileSystemLoader(ROOT / "templates"),
    autoescape=select_autoescape(["html"]),
)
html = templates.get_template("index.html").render(browser_demo=True)
(SITE / "index.html").write_text(html, encoding="utf-8")
