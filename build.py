"""Puts the map data into the page: python build.py"""
from pathlib import Path
here = Path(__file__).parent
page = (here / "src/index.src.html").read_text(encoding="utf8")
assert page.count("/*MAP*/") == 1
page = page.replace("/*MAP*/", (here / "src/map.json").read_text(encoding="utf8"))
(here / "index.html").write_text(page, encoding="utf8", newline="\n")
