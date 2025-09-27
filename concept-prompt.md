# Portable YouTube-to-MP3 Downloader for DJs – Concept Prompt

## Overview

Design a cross-platform, portable software application tailored for DJs, enabling the high-quality download and conversion of YouTube videos and playlists into MP3 files. The tool must be self-contained (no installation required), with a DJ-centric, dark-themed UI, and robust metadata/tagging support. Emphasis is placed on practical workflow integration, modularity, and legal compliance.

---

## Primary Features

- **Input Support**
  - Accept single YouTube video URLs and full playlists.
  - Clipboard auto-detection for YouTube links (user prompted on paste or automatic URL capture).

- **Audio Extraction & Conversion**
  - Extract audio and convert to MP3 with selectable quality presets:
    - 320kbps (highest DJ performance quality)
    - 192kbps (standard quality)
    - (Option: 128kbps for space-saving, non-performance uses)
  - Use `ffmpeg` for reliable, high-fidelity audio encoding.

- **Metadata Tagging**
  - Auto-populate ID3 tags: title, artist, album, genre.
  - Allow user override/edit before download.
  - Download cover art where available.

- **Batch Download Mode**
  - Queue multiple videos/playlists.
  - Progress bar for each item and global queue.
  - File renaming templates (e.g., `{artist} - {title}.mp3`).

- **User Workflow Enhancements**
  - Drag-and-drop YouTube links directly onto the app.
  - One-click export folder configuration (persistent across sessions).
  - Option to open export folder post-download.

---

## Portability Requirements

- **No Installation**
  - Distributed as a single executable (e.g., `TunePort.exe`, `TunePort.app`, `TunePort` binary).
  - All dependencies bundled or resolved at runtime (Python + PyInstaller, or Node.js + Electron).
- **USB Stick Ready**
  - Runs directly from removable media (no writes outside the app folder unless user-directed).
- **Cross-Platform**
  - Official builds for Windows, macOS, Linux.
  - Use Python 3.x, `ffmpeg`, and PyQt5/PySide6 for lightweight GUI, or Electron for web-based interface.

---

## UI/UX Elements

- **Dark Theme**
  - High-contrast UI, large controls, easy to use in low-light DJ booths.
- **Minimalist Layout**
  - Main window: input field, drag-and-drop zone, queue list, status/progress bars.
  - Settings panel for audio quality, metadata, export folder, advanced/pro user options.
- **Batch Queue Management**
  - Clear add/remove/reorder controls.
  - Inline metadata editing while queued.
- **Accessibility**
  - Keyboard shortcuts for core actions.
  - Scalable UI elements for touch or mouse operation.

---

## Advanced & Pro Options

- **Audio Processing**
  - Normalize volume levels (replay gain or peak normalization).
- **Playlist Handling**
  - Download playlists in chronological or reverse order.
  - Option to download only a segment (e.g., first 30 seconds for previewing).
- **Integration API**
  - Simple REST or CLI hooks for exporting directly to DJ software libraries (Serato, Rekordbox, Traktor).
  - Export cue points or BPM metadata if available.
- **Legal Best Practices**
  - Clear EULA/ToS screen on first launch.
  - Links to copyright information and responsible use guidelines.

---

## Modularity & Extension

- Modular codebase to allow easy addition of new platforms (e.g., SoundCloud, Mixcloud).
- Plugin framework for future custom integrations (e.g., lyrics, BPM analysis).

---

## Technical Stack Recommendation

- **Core:** Python 3.x, `yt-dlp` for YouTube download, `ffmpeg` for audio.
- **GUI:** PyQt5/PySide6 for native-feeling, portable desktop UI.
- **Packaging:** PyInstaller or equivalent to generate single-file executables for each OS.
- **Alternative:** Electron (Node.js + web tech stack) for consistency across OS with slightly larger footprint.

---

## Summary

This tool is designed to be a robust, plug-and-play solution for DJs seeking fast, reliable YouTube-to-MP3 conversion with professional-grade tagging and batch workflow support. By prioritizing portability, seamless DJ integration, and a focused feature set, it empowers DJs to build and manage sets efficiently—anywhere, anytime.