"""python3 build.py  ->  index.html (the game) and dev.html (same game, with window.__g for tests)"""
import json
from pathlib import Path
d = Path(__file__).parent
m = json.loads((d / "src/map.json").read_text(encoding="utf-8"))
s = (d / "src/game.html").read_text(encoding="utf-8")
s = s.replace("__TERRAIN__", (d / "src/terrain.js").read_text(encoding="utf-8"))
s = s.replace("__MAP__", json.dumps({k: m[k] for k in "awsn"}, ensure_ascii=False, separators=(",", ":")))
(d / "dev.html").write_text(s, encoding="utf-8")
i = s.index("window.__g={")
j = s.index("\n", i)
(d / "index.html").write_text(s[:i] + s[j + 1:], encoding="utf-8")
