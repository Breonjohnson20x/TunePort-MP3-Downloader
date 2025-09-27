# DJ YouTube to MP3 Converter

## Overview

This is a portable desktop application specifically designed for DJs to download and convert YouTube videos and playlists into high-quality MP3 audio files. The application focuses on providing DJ-specific features like quality presets optimized for performance, playlist order control, automatic metadata tagging, and audio normalization for consistent mixing. It supports both individual video downloads and batch playlist processing with multiple interface options including console mode and GUI mode.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Application Structure
- **Single-file Python application** - Monolithic design with `dj_youtube_downloader.py` as the main entry point
- **Class-based architecture** - `ConsoleDownloader` class handles core download functionality
- **Modular design** - Separation between console interface and download logic for future GUI integration

### Audio Processing Pipeline
- **YouTube video extraction** - Uses `yt-dlp` library for reliable video downloading
- **MP3 conversion** - FFmpeg integration for high-quality audio conversion with configurable bitrates (128kbps, 192kbps, 320kbps)
- **Metadata tagging** - Automatic ID3 tag application using `mutagen` library for organized music libraries
- **Audio normalization** - Optional volume leveling for consistent DJ mixing performance

### Interface Design
- **Console-first approach** - Terminal-based interface as primary implementation
- **Multi-interface support** - Architecture designed to support both console and PyQt6 GUI modes
- **Command-line arguments** - Direct URL processing capability for automation

### File Management
- **Organized output structure** - Automatic creation of DJ_Music folder in user's Downloads directory
- **Batch processing** - Support for multiple URL downloads and playlist handling
- **Quality presets** - DJ-optimized audio quality settings

### Error Handling
- **URL validation** - YouTube URL verification before processing
- **Graceful degradation** - Console mode fallback when GUI components unavailable

## External Dependencies

### Core Libraries
- **yt-dlp** - YouTube video downloading and extraction engine
- **mutagen** - Audio metadata manipulation and ID3 tagging
- **FFmpeg** - Audio conversion and processing (external binary dependency)

### GUI Framework
- **PyQt6** - Desktop GUI framework for future interface implementations

### Development Tools
- **pyinstaller** - Application packaging for portable executable creation
- **requests** - HTTP client for additional web interactions

### System Requirements
- **Python 3.11+** - Modern Python runtime with latest features
- **Internet connection** - Required for YouTube content access
- **Cross-platform support** - Windows, macOS, and Linux compatibility through Python and FFmpeg