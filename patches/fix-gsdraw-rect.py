#!/usr/bin/env python3
"""Adapt GsDraw.spotlight to the existing shared GunsmithLayout.Rect type."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
source = root / "src/main/java/com/taczattachmentscreenrevamp/client/widget/GsDraw.java"
content = source.read_text(encoding="utf-8")
import_statement = "import com.taczattachmentscreenrevamp.client.screen.GunsmithLayout.Rect;\n"
anchor = "import com.taczattachmentscreenrevamp.client.screen.GunsmithColors;\n"

if import_statement not in content:
    if anchor not in content:
        raise SystemExit("Expected GunsmithColors import was not found; refusing to modify source.")
    content = content.replace(anchor, anchor + import_statement, 1)
    source.write_text(content, encoding="utf-8")

print("GsDraw now uses the shared GunsmithLayout.Rect type.")
