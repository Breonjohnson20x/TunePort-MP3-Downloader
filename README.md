# DJ YouTube to MP3 Converter v1.0

A portable application specifically designed for DJs to download and convert YouTube videos and playlists into high-quality MP3 audio files.

## Features

### Core Functionality
- ✅ **YouTube Video Downloads** - Support for individual video links
- ✅ **Playlist Support** - Download entire playlists with order control
- ✅ **High-Quality MP3 Conversion** - 320kbps, 192kbps, and 128kbps presets
- ✅ **Batch Processing** - Download multiple URLs efficiently
- ✅ **Metadata Tagging** - Automatic ID3 tags for organized music library
- ✅ **Audio Normalization** - Volume leveling for consistent DJ mixing

### DJ-Specific Features
- 🎧 **Quality Presets** - Optimized for DJ performance
- 📋 **Playlist Order Control** - Original or reverse download order
- 🏷️ **Automatic Tagging** - Title, artist, album, and genre metadata
- ⚡ **Fast Processing** - Efficient batch downloads for large collections
- 📁 **Organized Output** - Clean file structure for DJ software import

### Interface Options
- 🖥️ **Console Mode** - Terminal-based interface (current)
- 🎨 **GUI Mode** - Dark-themed PyQt6 interface (when available)
- 📋 **Command Line** - Direct URL processing via arguments

## Installation & Setup

### Prerequisites
- Python 3.11+
- FFmpeg (for audio conversion)
- Internet connection

### Dependencies
```bash
pip install yt-dlp PyQt6 mutagen requests pyinstaller
```

### Quick Start
```bash
# Interactive mode
python dj_youtube_downloader.py

# Direct download
python dj_youtube_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID" 320kbps
```

## Usage Guide

### Interactive Console Mode
1. Run the application: `python dj_youtube_downloader.py`
2. Choose from the menu options:
   - **1**: Download single video
   - **2**: Download playlist (with order control)
   - **3**: Batch download multiple URLs
   - **4**: View quality settings and features
   - **5**: Change output folder
   - **6**: Exit

### Quality Settings
- **320kbps** - Best quality, larger files (recommended for professional use)
- **192kbps** - Good quality, balanced size (default, suitable for most DJ needs)
- **128kbps** - Fast download, smaller files (backup/preview purposes)

### Advanced Features
- **Audio Normalization**: Equalizes volume levels across tracks for consistent mixing
- **Playlist Order**: Download in original sequence or reverse order
- **Metadata Tagging**: Automatic ID3 tags including title, artist, album, and genre
- **Batch Processing**: Queue multiple downloads for efficient processing

## Portability Features

### Creating Portable Executable
```bash
# Create standalone executable
pyinstaller --onefile --noconsole dj_youtube_downloader.py

# The executable will be in the 'dist' folder
```

### USB Drive Setup
1. Create portable executable using PyInstaller
2. Copy the executable to your USB drive
3. Ensure FFmpeg is available on target systems
4. Run directly from USB - no installation required

### Cross-Platform Compatibility
- **Windows**: Full support with GUI and console modes
- **macOS**: Compatible with console mode, GUI requires additional setup
- **Linux**: Native support for all features

## Output Structure

```
Downloads/DJ_Music/
├── Song Title 1.mp3
├── Song Title 2.mp3
└── Song Title 3.mp3
```

Each file includes:
- **Title**: Extracted from video title
- **Artist**: "YouTube Audio"
- **Album**: "DJ Collection"
- **Genre**: "Electronic/Dance"

## Legal Considerations

⚠️ **Important**: This tool is for personal use only. Ensure you have permission to download content and comply with:
- YouTube's Terms of Service
- Copyright laws in your jurisdiction
- Fair use guidelines
- Content creator rights

## Troubleshooting

### Common Issues
1. **FFmpeg not found**: Install FFmpeg and ensure it's in your system PATH
2. **Permission errors**: Check write permissions for output folder
3. **Network errors**: Verify internet connection and URL validity
4. **Quality issues**: Try lower quality settings for problematic videos

### Performance Tips
- Use 192kbps for best balance of quality and speed
- Enable normalization for consistent volume levels
- Use batch mode for multiple downloads
- Choose appropriate output folder with sufficient storage

## Technical Details

### Architecture
- **Core**: yt-dlp for YouTube integration
- **Audio**: FFmpeg for MP3 conversion
- **Interface**: PyQt6 (GUI) / Console (fallback)
- **Metadata**: Mutagen for ID3 tag management
- **Portability**: PyInstaller for executable creation

### DJ Software Integration
The converted MP3 files are compatible with:
- Serato DJ
- Rekordbox
- Virtual DJ
- Traktor
- djay Pro

---

**Version**: 1.0  
**License**: Personal Use  
**Support**: Check documentation and troubleshooting section