#!/usr/bin/env python3
"""Apply the verified 1.0.0 compile fix to the unpacked source bundle."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
source = root / "src/main/java/com/taczattachmentscreenrevamp/client/widget/GsDraw.java"
text = source.read_text(encoding="utf-8")
marker = "    private GsDraw() {}\n"
record = """    private GsDraw() {}

    /** Integer GUI rectangle used by the spotlight drawing helper. */
    public record Rect(int x, int y, int w, int h) {
        public int right() { return x + w; }
        public int bottom() { return y + h; }
    }
"""
if "public record Rect(int x, int y, int w, int h)" not in text:
    if marker not in text:
        raise SystemExit("Expected GsDraw insertion point was not found; refusing to modify source.")
    text = text.replace(marker, record, 1)
    source.write_text(text, encoding="utf-8")
print("GsDraw.Rect compile fix applied.")
