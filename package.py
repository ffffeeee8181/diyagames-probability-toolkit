import hashlib
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)

# 1. JS syntax check on inline <script> and sw.js
html_txt = (ROOT / "index.html").read_text(encoding="utf-8")
scripts = re.findall(r"<script>(.*?)</script>", html_txt, re.S)
assert len(scripts) == 1
with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
    tf.write(scripts[0])
    tmp_js = tf.name
subprocess.run(["node", "--check", tmp_js], check=True)
subprocess.run(["node", "--check", str(ROOT / "sw.js")], check=True)

# 2. Package HTML5 ZIP (ready for Itch.io HTML5 embed + GitHub Releases + Softonic)
zip_path = DIST / "diyagames-probability-toolkit-v1.0.0-html5.zip"
FILES = ["index.html", "manifest.webmanifest", "icon.svg", "sw.js", "README.md", "LICENSE"]
with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for name in FILES:
        zf.write(ROOT / name, arcname=name)

digest = hashlib.sha256(zip_path.read_bytes()).hexdigest()
(DIST / "SHA256SUMS.txt").write_text(f"{digest}  {zip_path.name}\n", encoding="utf-8")
print("TOOLKIT_BUILT_OK:", zip_path, zip_path.stat().st_size, "sha256=", digest)
