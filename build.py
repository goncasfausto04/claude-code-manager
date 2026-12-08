#!/usr/bin/env python3
"""Bundle src/claude_manager.py + src/index.html into one executable file.

    python3 build.py              -> dist/claude-code-manager
    python3 build.py --install    -> ~/Applications/claude-code-manager (then just open it once)
    python3 build.py OUTPUT_PATH  -> anywhere you like
"""
import os
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if "--install" in sys.argv:
    out = Path.home() / "Applications" / "claude-code-manager"
elif args:
    out = Path(args[0]).expanduser()
else:
    out = here / "dist" / "claude-code-manager"

src = (here / "src" / "claude_manager.py").read_text(encoding="utf-8")
page = (here / "src" / "index.html").read_text(encoding="utf-8")
marker = "EMBEDDED_PAGE = None"
assert src.count(marker) == 1, "embed marker not found"
bundle = src.replace(marker, "EMBEDDED_PAGE = " + repr(page), 1)

out.parent.mkdir(parents=True, exist_ok=True)
tmp = out.with_name(out.name + ".tmp")
tmp.write_text(bundle, encoding="utf-8")
os.chmod(tmp, 0o755)
tmp.replace(out)
print(f"Built {out} ({out.stat().st_size // 1024} KB)")
