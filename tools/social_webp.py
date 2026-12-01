#!/usr/bin/env python3
"""Writes branding/<project>/png/social-preview.webp beside each social-preview.png
(the PNG the kit's export renders, tools/export-branding.mjs): the same image,
lighter, for the pages' og:image; the PNG stays as the fallback for the
scrapers that do not read WebP. Run it after the export:

    python3 tools/social_webp.py

Needs Pillow. The WebP is deterministic for a given PNG, so a second run
changes nothing."""
from pathlib import Path

from PIL import Image

BRANDING = Path(__file__).resolve().parent.parent / "branding"


def main() -> None:
    for png in sorted(BRANDING.glob("*/png/social-preview.png")):
        webp = png.with_suffix(".webp")
        with Image.open(png) as image:
            image.convert("RGB").save(webp, "WEBP", quality=82, method=6)
        print(f"{webp.relative_to(BRANDING.parent)}: {png.stat().st_size // 1024} KB -> {webp.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
