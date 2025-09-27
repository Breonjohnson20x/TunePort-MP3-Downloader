# DJ YouTube to MP3 Converter - Distribution Guide

## 📦 Portable Executable

The application has been packaged into a single portable executable file that requires **no installation**.

### 🚀 Quick Start
1. Download the `DJ_YouTube_Downloader` executable from the `release/` folder
2. Copy it to any location (USB stick, desktop, etc.)
3. Double-click to run or use from command line

### 💻 System Requirements
- **Linux**: x86_64 architecture (built for)
- **Windows/macOS**: Rebuild required using PyInstaller on target platform
- **Internet connection** for YouTube downloads
- **~22MB disk space** for the executable

### 🎧 Usage
**Interactive Menu:**
```bash
./DJ_YouTube_Downloader
```

**Direct Command Line:**
```bash
./DJ_YouTube_Downloader "https://youtube.com/watch?v=VIDEO_ID"
```

### 📁 Output Location
- Creates folder: `~/Downloads/DJ_Music/`
- All MP3 files saved with proper metadata
- Compatible with DJ software (Serato, Rekordbox, etc.)

### 🔧 Features Included
✅ YouTube video & playlist downloads  
✅ High-quality MP3 conversion (320/192/128 kbps)  
✅ Batch processing with progress tracking  
✅ Automatic metadata tagging  
✅ DJ-optimized quality presets  
✅ Playlist order control  
✅ Professional console interface  

### 📱 Building for Other Platforms

**Windows:**
```bash
pyinstaller --onefile --console --name "DJ_YouTube_Downloader.exe" src/dj_youtube_downloader.py
```

**macOS:**
```bash
pyinstaller --onefile --console --name "DJ_YouTube_Downloader" src/dj_youtube_downloader.py
```

### 🎵 Distribution Ready
The executable is fully self-contained and can be distributed via:
- USB drives
- File sharing
- Cloud storage
- Direct download

No Python installation or dependencies required on target machines!