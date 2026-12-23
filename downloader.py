pkg update && pkg upgrade -y
pkg install python ffmpeg -y
pip install yt-dlp

#!/usr/bin/env python3
import os
import sys
import subprocess
import time
import re
from pathlib import Path

DOWNLOAD_DIR = Path.home() / "YouTube"
DOWNLOAD_DIR.mkdir(exist_ok=True)

def extract_links(text):
    """Extract YouTube links from clipboard text."""
    pattern = r'(https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/shorts/)[\w\-]+)'
    return re.findall(pattern, text)

def download(url):
    """Download video/audio using yt-dlp."""
    cmd = [
        "yt-dlp",
        "-f", "bestvideo+bestaudio/best",
        "--merge-output-format", "mp4",
        "-o", f"{DOWNLOAD_DIR}/%(title)s.%(ext)s",
        "--no-playlist",
        "--quiet",
        "--no-warnings",
        url
    ]
    try:
        subprocess.run(cmd, check=True)
        print(f"[✓] Downloaded: {url}")
    except subprocess.CalledProcessError:
        print(f"[✗] Failed: {url}")

def main():
    print("[*] YouTube Auto-Downloader running...")
    print(f"[*] Saving to: {DOWNLOAD_DIR}")
    print("[*] Copy a YouTube link to clipboard. Press Ctrl+C to stop.\n")

    last_clip = ""
    while True:
        try:
            # Get clipboard content (requires termux-api)
            clip = subprocess.check_output(
                ["termux-clipboard-get"],
                stderr=subprocess.DEVNULL
            ).decode("utf-8", errors="ignore").strip()

            if clip and clip != last_clip:
                links = extract_links(clip)
                for url in links:
                    print(f"[+] Found link: {url}")
                    download(url)
                last_clip = clip

        except subprocess.CalledProcessError:
            pass
        except KeyboardInterrupt:
            print("\n[*] Stopped.")
            break
        except Exception as e:
            print(f"[!] Error: {e}")

        time.sleep(3)

if __name__ == "__main__":
    main()

