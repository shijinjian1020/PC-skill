---
name: mpkg-MP4
version: 1.0.0
description: |
  Convert .mpkg files (PKGM container format used by wallpaper apps) to MP4 video.
  Use when the user asks to convert, extract, or "转" .mpkg files on their desktop,
  or says anything like "把mpkg转成mp4", "提取mpkg里的视频", "转换mpkg文件" etc.
  This skill finds .mpkg files on the desktop, extracts the embedded MP4 video from
  the PKGM container, and saves them as .mp4 files.
allowed-tools:
  - Bash
  - Read
triggers:
  - 转mpkg
  - mpkg转MP4
  - 提取mpkg
  - convert mpkg
---

# mpkg-MP4 Converter

Extracts MP4 video files from PKGM container files (.mpkg) commonly used by wallpaper applications.

## Workflow

1. **Find .mpkg files** — Check the user's Desktop for any .mpkg files
2. **Extract MP4** — Run the extraction script on each file found
3. **Report result** — Tell the user which files were converted and their sizes

## Script

The extraction logic is in `scripts/extract.py`. Run it directly:

```bash
python <skill-path>/scripts/extract.py
```

Or with specific files:

```bash
python <skill-path>/scripts/extract.py "C:/Users/pc/Desktop/1.mpkg"
```

## How it works

The PKGM format (header: `PKGM0014`) is a simple container that bundles:
- A preview JPEG image
- Project configuration (JSON)
- Scene configuration (JSON)
- The actual MP4 video file

The script finds the `ftyp` MP4 box header, then extracts from that point to the end
of the file (trimming any trailing garbage after the `moov` box).
