#!/usr/bin/env python3
"""
DJ YouTube to MP3 Converter
A portable application for DJs to download and convert YouTube videos to high-quality MP3 files.
"""

import sys
import os
import re
import threading
import json
from pathlib import Path
from typing import Optional, List, Dict, Any
from urllib.parse import urlparse, parse_qs

import yt_dlp
import mutagen
from mutagen.id3 import ID3
from mutagen.id3._frames import TIT2, TPE1, TALB, TCON


class ConsoleDownloader:
    """Console version of the YouTube downloader for environments without GUI"""
    
    def __init__(self):
        self.output_folder = str(Path.home() / "Downloads" / "DJ_Music")
        Path(self.output_folder).mkdir(parents=True, exist_ok=True)
        
    def download_video(self, url: str, quality: str = "192kbps", normalize_audio: bool = True, playlist_order: str = "original"):
        """Download a single video or playlist"""
        print(f"\n🎵 DJ YouTube to MP3 Converter v1.0")
        print(f"📁 Output folder: {self.output_folder}")
        print(f"🎧 Quality: {quality}")
        print(f"🔗 URL: {url}")
        print("-" * 60)
        
        if not self.is_youtube_url(url):
            print("❌ Error: Invalid YouTube URL")
            return False
            
        quality_map = {
            '320kbps': '320',
            '192kbps': '192', 
            '128kbps': '128'
        }
        
        # Configure audio processing
        postprocessors = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': quality_map.get(quality, '192'),
        }]
        
        # Add normalization if requested (applies loudnorm filter during extraction)
        if normalize_audio:
            postprocessors.append({
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp3',
            })
            postprocessors.append({
                'key': 'ExecAfterDownload',
                'exec_cmd': 'ffmpeg -i {} -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a libmp3lame -b:a {}k {}.normalized.mp3 && mv {}.normalized.mp3 {}',
            })
        
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': os.path.join(self.output_folder, '%(title)s.%(ext)s'),
            'postprocessors': postprocessors,
            'quiet': False,
            'playlistreverse': playlist_order == "reverse",
            'progress_hooks': [self._progress_hook],
        }
        
        try:
            print("🔍 Extracting video information...")
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                if 'entries' in info:  # Playlist
                    print(f"📋 Playlist detected: {info.get('title', 'Unknown Playlist')}")
                    print(f"📊 Found {len(info['entries'])} videos")
                else:  # Single video
                    print(f"🎵 Video: {info.get('title', 'Unknown')}")
                    print(f"⏱️ Duration: {self.format_duration(info.get('duration', 0))}")
                
                print("\n🚀 Starting download and conversion...")
                ydl.download([url])
                
                # Apply metadata tagging to downloaded files
                self.apply_metadata_tags()
                
                print("\n✅ Download completed successfully!")
                print(f"📁 Files saved to: {self.output_folder}")
                return True
                
        except Exception as e:
            print(f"\n❌ Error occurred: {str(e)}")
            return False
            
    def is_youtube_url(self, url: str) -> bool:
        """Check if the URL is a valid YouTube URL"""
        youtube_patterns = [
            r'https?://(?:www\.)?youtube\.com/watch\?v=[\w-]+',
            r'https?://(?:www\.)?youtube\.com/playlist\?list=[\w-]+',
            r'https?://youtu\.be/[\w-]+',
        ]
        
        for pattern in youtube_patterns:
            if re.match(pattern, url.strip()):
                return True
        return False
        
    def format_duration(self, seconds: int) -> str:
        """Format duration in seconds to MM:SS format"""
        if not seconds:
            return "Unknown"
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes:02d}:{seconds:02d}"
        
    def _progress_hook(self, d):
        """Progress callback for yt-dlp downloads"""
        if d['status'] == 'downloading':
            if 'total_bytes' in d:
                downloaded = d.get('downloaded_bytes', 0)
                total = d['total_bytes']
                percent = int((downloaded / total) * 100)
                speed = d.get('speed', 0)
                speed_str = f"{speed/1024/1024:.1f} MB/s" if speed else "Unknown"
                print(f"\r⬇️  {percent:3d}% | {speed_str} | {downloaded//1024//1024}MB/{total//1024//1024}MB", end="", flush=True)
            elif 'downloaded_bytes' in d:
                downloaded = d['downloaded_bytes']
                speed = d.get('speed', 0)
                speed_str = f"{speed/1024/1024:.1f} MB/s" if speed else "Unknown"
                print(f"\r⬇️  Downloading... | {speed_str} | {downloaded//1024//1024}MB", end="", flush=True)
        elif d['status'] == 'finished':
            print("\n🎵 Converting to MP3...")
        elif d['status'] == 'error':
            print("\n❌ Download error occurred")
        
    def apply_metadata_tags(self):
        """Apply metadata tags to downloaded MP3 files"""
        try:
            # Find all MP3 files in the output folder
            mp3_files = list(Path(self.output_folder).glob("*.mp3"))
            
            for mp3_file in mp3_files:
                print(f"🏷️ Tagging: {mp3_file.name}")
                
                try:
                    # Load the MP3 file
                    audio_file = mutagen.File(str(mp3_file))
                    
                    if audio_file is None:
                        continue
                        
                    # Add ID3 tags if not present
                    if not hasattr(audio_file, 'tags') or audio_file.tags is None:
                        audio_file.add_tags()
                    
                    # Extract title from filename (remove .mp3 extension)
                    title = mp3_file.stem
                    
                    # Set basic metadata
                    audio_file.tags["TIT2"] = TIT2(encoding=3, text=title)  # Title
                    audio_file.tags["TPE1"] = TPE1(encoding=3, text="YouTube Audio")  # Artist
                    audio_file.tags["TALB"] = TALB(encoding=3, text="DJ Collection")  # Album
                    audio_file.tags["TCON"] = TCON(encoding=3, text="Electronic/Dance")  # Genre
                    
                    # Save the tags
                    audio_file.save()
                    
                except Exception as e:
                    print(f"⚠️ Warning: Could not tag {mp3_file.name}: {e}")
                    
        except Exception as e:
            print(f"⚠️ Warning: Metadata tagging failed: {e}")
            
    def batch_download(self, urls: List[str], quality: str = "192kbps", normalize_audio: bool = True):
        """Download multiple URLs in batch with progress tracking"""
        print(f"\n📋 Starting batch download of {len(urls)} items...")
        print(f"🎧 Quality: {quality} | 🔊 Normalization: {'On' if normalize_audio else 'Off'}")
        print("=" * 60)
        
        successful = 0
        failed = 0
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}] Processing item {i}")
            print(f"🔗 URL: {url[:50]}{'...' if len(url) > 50 else ''}")
            
            try:
                if self.download_video(url, quality, normalize_audio):
                    successful += 1
                    print(f"\n✅ Item {i}/{len(urls)} completed successfully")
                else:
                    failed += 1
                    print(f"\n❌ Item {i}/{len(urls)} failed")
            except KeyboardInterrupt:
                print(f"\n\n⏹️  Batch download cancelled by user")
                print(f"📊 Progress: {i-1}/{len(urls)} processed before cancellation")
                break
            except Exception as e:
                failed += 1
                print(f"\n❌ Item {i}/{len(urls)} failed with error: {e}")
                
        print(f"\n📈 Batch Download Summary:")
        print(f"✅ Successful: {successful}")
        print(f"❌ Failed: {failed}")
        print(f"📊 Total: {successful + failed}/{len(urls)}")
        print(f"📁 All files saved to: {self.output_folder}")
        
    def interactive_mode(self):
        """Interactive console mode"""
        print("🎵 DJ YouTube to MP3 Converter v1.0")
        print("=" * 50)
        print("Features:")
        print("• Download YouTube videos and playlists")
        print("• Convert to high-quality MP3")
        print("• DJ-optimized audio processing")
        print("• Batch processing support")
        print("• Metadata tagging and normalization")
        print("=" * 50)
        
        while True:
            print("\nOptions:")
            print("1. Download single video")
            print("2. Download playlist")
            print("3. Batch download (multiple URLs)")
            print("4. View quality settings info")
            print("5. Change output folder")
            print("6. Exit")
            
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == "1" or choice == "2":
                url = input("Enter YouTube URL: ").strip()
                if url:
                    quality = input("Quality (320kbps/192kbps/128kbps) [default: 192kbps]: ").strip()
                    if not quality:
                        quality = "192kbps"
                    
                    normalize = input("Normalize audio levels? (y/n) [default: y]: ").strip().lower()
                    normalize_audio = normalize != 'n'
                    
                    if choice == "2":  # Playlist
                        order = input("Playlist order (original/reverse) [default: original]: ").strip().lower()
                        playlist_order = "reverse" if order == "reverse" else "original"
                    else:
                        playlist_order = "original"
                    
                    self.download_video(url, quality, normalize_audio, playlist_order)
                    
            elif choice == "3":
                print("\nBatch Download Mode")
                print("Enter YouTube URLs (one per line). Type 'done' when finished:")
                urls = []
                while True:
                    url = input("URL: ").strip()
                    if url.lower() == 'done':
                        break
                    if url and self.is_youtube_url(url):
                        urls.append(url)
                        print(f"Added: {url}")
                    elif url:
                        print("Invalid YouTube URL, skipped.")
                        
                if urls:
                    quality = input("Quality for all (320kbps/192kbps/128kbps) [default: 192kbps]: ").strip()
                    if not quality:
                        quality = "192kbps"
                    
                    normalize = input("Normalize audio levels for all? (y/n) [default: y]: ").strip().lower()
                    normalize_audio = normalize != 'n'
                    
                    self.batch_download(urls, quality, normalize_audio)
                else:
                    print("No valid URLs provided.")
                    
            elif choice == "4":
                print("\nQuality Settings:")
                print("• 320kbps - Best quality (larger files)")
                print("• 192kbps - Good quality (recommended)")
                print("• 128kbps - Fast download (smaller files)")
                print("\nAdvanced Features:")
                print("• Audio normalization - Equalizes volume levels for DJ mixing")
                print("• Playlist order control - Download in original or reverse order")
                print("• Metadata tagging - Automatic ID3 tags for organized library")
                print("• Batch processing - Download multiple URLs efficiently")
                
            elif choice == "5":
                new_folder = input(f"Current folder: {self.output_folder}\nEnter new folder path: ").strip()
                if new_folder and os.path.exists(os.path.dirname(new_folder)):
                    self.output_folder = new_folder
                    Path(self.output_folder).mkdir(parents=True, exist_ok=True)
                    print(f"✅ Output folder changed to: {self.output_folder}")
                else:
                    print("❌ Invalid folder path")
                    
            elif choice == "6":
                print("👋 Thanks for using DJ YouTube to MP3 Converter!")
                break
                
            else:
                print("❌ Invalid choice. Please enter 1-6.")


def main():
    """Main application entry point"""
    console_app = ConsoleDownloader()
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        url = sys.argv[1]
        quality = sys.argv[2] if len(sys.argv) > 2 else "192kbps"
        console_app.download_video(url, quality)
    else:
        console_app.interactive_mode()


if __name__ == "__main__":
    main()