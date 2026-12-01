"""Use the canonical origin and base path returned by configure-pages."""
import json
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

origin = os.environ["SITE_ORIGIN"].rstrip("/")
base = os.environ.get("SITE_BASE_PATH", "").rstrip("/")
parts = urlsplit(origin)
if parts.scheme != "https" or not parts.netloc or parts.path or parts.query or parts.fragment:
    raise SystemExit(f"Invalid GitHub Pages origin: {origin!r}")
if base and (not base.startswith("/") or "//" in base or ".." in base or "?" in base or "#" in base):
    raise SystemExit(f"Invalid GitHub Pages base path: {base!r}")
config = Path("_config.yml")
text = config.read_text(encoding="utf-8")
for key, value in (("url", origin), ("baseurl", base)):
    text, count = re.subn(r"^" + key + r":.*$", lambda _: f"{key}: {json.dumps(value)}", text, flags=re.M)
    if count != 1:
        raise SystemExit(f"Expected exactly one {key} setting in _config.yml")
config.write_text(text, encoding="utf-8")
print(f"Publishing site at {origin}{base}/")
